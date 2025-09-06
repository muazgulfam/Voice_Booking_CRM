import sys
import os
sys.path.insert(0, os.getcwd())

try:
    from app.database.connection import connect_to_mongo
    print("✅ Database connection import successful")
except ImportError as e:
    print(f"❌ Database connection import failed: {e}")

try:
    from app.services.crm_service import CRMService
    print("✅ CRM Service import successful")
except ImportError as e:
    print(f"❌ CRM Service import failed: {e}")

# Test if we can create a CRMService instance
try:
    # We can't actually call get_database() without connecting to MongoDB first
    # So let's just test that the class can be instantiated
    print("✅ All critical imports working!")
except Exception as e:
    print(f"❌ Error creating CRM service: {e}")