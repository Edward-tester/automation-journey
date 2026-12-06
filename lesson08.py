import json
from datetime import datetime

ticket ={"id": "FITS-768", "firmware": ""}
print(json.dumps(ticket, indent=2))   
print(datetime.now().strftime("%Y-%m-%d %H:%M"))