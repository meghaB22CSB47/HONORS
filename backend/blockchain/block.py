import hashlib
import json
import time


class Block:
    def __init__(
        self,
        index,
        timestamp,
        data,
        previous_hash,
        signature="",
        nonce=0,
        miner_id=None,
        difficulty=None
    ):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.signature = signature
        self.nonce = nonce
        self.miner_id = miner_id
        self.difficulty = difficulty
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True)

        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, difficulty):
        target = "0" * difficulty

        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()

        print(f"⛏️ Block #{self.index} mined: {self.hash[:32]}...")

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce,
            "hash": self.hash,
            "signature": self.signature,
            "miner_id": self.miner_id,
            "difficulty": self.difficulty
        }