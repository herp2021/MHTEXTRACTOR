import email
from email import policy
import os

os.makedirs("screenshots", exist_ok=True)

with open("steps.mht", "rb") as f:
    msg = email.message_from_binary_file(f, policy=policy.default)

for part in msg.walk():
    if part.get_content_type() == "image/jpeg":
        filename = part.get("Content-Location", "image.jpg")
        out_path = os.path.join("screenshots", filename)
        with open(out_path, "wb") as out:
            out.write(part.get_payload(decode=True))
        print(f"Saved: {out_path}")