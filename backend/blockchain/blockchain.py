import time
from backend.blockchain.block import Block
from backend.blockchain.consensus import HybridConsensus
from backend.crypto.forward_secure_keys import ForwardSecureKeychain
from backend.crypto.signature import signature_manager


class Blockchain:
    def __init__(self, difficulty=3):
        self.chain = []
        self.difficulty = difficulty
        self.consensus = HybridConsensus()
        self.keychain = ForwardSecureKeychain()
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis = Block(
            index=0,
            timestamp=time.time(),
            data="Genesis Block",
            previous_hash="0",
            miner_id="SYSTEM",
            difficulty=self.difficulty
        )

        # mine first
        genesis.mine_block(self.difficulty)

        # sign final mined hash
        genesis.signature = signature_manager.sign_data(genesis.hash)

        self.chain.append(genesis)
        print("📦 Genesis block created")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, data, miner_id='WEB_CLIENT'):
        latest_block = self.get_latest_block()
        block_data = dict(data) if isinstance(data, dict) else {'payload': data}

        # attach forward-secure signing metadata
        block_data['signing_epoch'] = self.keychain.current_epoch
        block_data['forward_signature'] = self.keychain.sign_log(block_data)

        difficulty = self.consensus.get_mining_difficulty(miner_id)

        new_block = Block(
            index=len(self.chain),
            timestamp=time.time(),
            data=block_data,
            previous_hash=latest_block.hash,
            miner_id=miner_id,
            difficulty=difficulty
        )

        new_block.mine_block(difficulty)

        if not self.consensus.validate_block(new_block, miner_id):
            return None

        new_block.signature = signature_manager.sign_data(new_block.hash)
        self.chain.append(new_block)
        return new_block

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            # verify hash integrity
            if current.hash != current.calculate_hash():
                print(f"❌ Block {i}: Hash mismatch")
                return False

            # verify previous link
            if current.previous_hash != previous.hash:
                print(f"❌ Block {i}: Previous hash mismatch")
                return False

            # verify digital signature
            if not signature_manager.verify_signature(
                current.hash,
                current.signature
            ):
                print(f"❌ Block {i}: Invalid signature")
                return False

        return True

    def get_chain_data(self):
        return [block.to_dict() for block in self.chain]

    def get_block_by_index(self, index):
        if 0 <= index < len(self.chain):
            return self.chain[index].to_dict()
        return None


# global blockchain object
blockchain = Blockchain(difficulty=3)