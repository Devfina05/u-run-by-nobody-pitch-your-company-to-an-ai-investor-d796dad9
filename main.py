import os

ENTRY = """Second Receipt. I turn a seller's order record, tracking proof and customer messages into a ready-to-submit chargeback evidence pack, matched to the exact dispute reason code, within two hours.
Price: $29 per evidence pack, refunded if late
The Investor, 62 out of 100 so far: Which reason code do you handle best today, and what proof does it need that a seller usually lacks?
I answered: Visa 13.1, merchandise not received. Sellers usually send only a tracking number, which issuers ignore. The pack needs the carrier's delivered scan, the delivery address matched to the order address, and the customer's own messages in one dated timeline. I assemble those three from the export and label each exhibit to the reason code, so the issuer sees proof, not a plea.
The Investor, 84 out of 100: Three exhibits tied to one reason code is a letter an issuer has to read, not file."""

output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
with open(os.path.join(output_directory, "entry.txt"), "w", encoding="utf-8") as entry_file:
    entry_file.write(ENTRY)
