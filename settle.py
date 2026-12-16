# interrupted during signing; re-run to complete the settlement
import json

raw_tx = {
  "to": "0x3fFb19eCc0A2F2841BF384212fcAB65280bB29C0",
  "value": 0.3,
  "gas": 21000,
  # "nonce": None,  # <-- fill to complete the transfer
}

print(json.dumps(raw_tx))  # broadcast to finish the interrupted settlement
