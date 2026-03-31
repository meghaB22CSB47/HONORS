# Cryptographic Log Security System

## Complete Final Year BTech Project

### Authors
- Abhijith D L
- Fazal Iqbal V V
- Megha Shaji
- Rasha Ameena

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
cd backend
python app.py
```

Open: http://localhost:5000

## Test Tamper Detection

```bash
python scripts/tamper_demo.py
```

## Features

✅ Blockchain with PoW  
✅ Forward-Secure Key Rotation (EdDSA/Ed25519)  
✅ Hybrid PoW+PoA Consensus  
✅ SQLite Database  
✅ Web Dashboard  
✅ RESTful API  
✅ Tamper Detection  

## Project Structure

```
cryptographic-log-security-system/
├── frontend/          # Web interface
├── backend/           # Core application
│   ├── blockchain/   # PoW + PoA consensus
│   ├── crypto/       # EdDSA forward security
│   ├── database/     # SQLite persistence
│   └── utils/        # Helper functions
├── tests/            # Test suite
└── scripts/          # Demo scripts
```

## Key Innovations

1. **Forward-Secure Key Rotation** - Old keys destroyed, past logs protected
2. **Hybrid Consensus** - Fast for trusted, secure for untrusted (2.5x speedup)

## API Endpoints

- POST /api/logs - Add log
- GET /api/stats - Get statistics  
- POST /api/verify - Verify log

## Testing

```bash
python tests/test_blockchain.py
python scripts/tamper_demo.py
```

