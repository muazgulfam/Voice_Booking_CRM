import sys
import os
sys.path.insert(0, os.getcwd())

try:
    from app.database.connection import connect_to_mongo
    print("✅ Database connection import successful")
except ImportError as e:
    print(f"❌ Database connection import failed: {e}")

try:
    from app.models.crm_models import Player, Arena, Booking
    print("✅ Models import successful")
except ImportError as e:
    print(f"❌ Models import failed: {e}")

try:
    from app.services.crm_service import CRMService
    print("✅ CRM Service import successful")
except ImportError as e:
    print(f"❌ CRM Service import failed: {e}")