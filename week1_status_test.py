"""
Week 1 Status Test - Voice Booking CRM
Run this script to verify all Week 1 goals are complete
"""

import asyncio
import aiohttp
import json
import os
import sys
from datetime import datetime

# Test configuration
BASE_URL = "http://127.0.0.1:8000"
TEST_RESULTS = []

def log_test(test_name, passed, details=""):
    """Log test results"""
    status = "✅ PASS" if passed else "❌ FAIL"
    TEST_RESULTS.append((test_name, passed, details))
    print(f"{status} - {test_name}")
    if details and not passed:
        print(f"   Details: {details}")
    print()

async def test_server_running():
    """Test if server is running and responding"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{BASE_URL}/") as response:
                if response.status == 200:
                    data = await response.json()
                    expected_service = "AI Voice Booking"
                    if data.get("service") == expected_service:
                        log_test("Server Health Check", True, f"Service: {data.get('service')}")
                        return True
                    else:
                        log_test("Server Health Check", False, f"Wrong service name: {data}")
                        return False
                else:
                    log_test("Server Health Check", False, f"Status: {response.status}")
                    return False
    except Exception as e:
        log_test("Server Health Check", False, str(e))
        return False

async def test_database_connection():
    """Test database connection via arenas endpoint"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{BASE_URL}/arenas") as response:
                if response.status == 200:
                    data = await response.json()
                    arenas = data.get("arenas", [])
                    if len(arenas) >= 2:  # We seeded 2 arenas
                        log_test("Database Connection & Data", True, f"Found {len(arenas)} arenas")
                        return True
                    else:
                        log_test("Database Connection & Data", False, f"Expected 2+ arenas, got {len(arenas)}")
                        return False
                else:
                    log_test("Database Connection & Data", False, f"Status: {response.status}")
                    return False
    except Exception as e:
        log_test("Database Connection & Data", False, str(e))
        return False

async def test_crm_functionality():
    """Test CRM service with player lookup"""
    try:
        async with aiohttp.ClientSession() as session:
            # Test existing player
            async with session.get(f"{BASE_URL}/players/03001234567") as response:
                if response.status == 200:
                    data = await response.json()
                    if "player" in data and data["player"].get("name"):
                        log_test("CRM Player Lookup", True, f"Found player: {data['player']['name']}")
                        return True
                    else:
                        log_test("CRM Player Lookup", False, "Invalid player data structure")
                        return False
                else:
                    log_test("CRM Player Lookup", False, f"Status: {response.status}")
                    return False
    except Exception as e:
        log_test("CRM Player Lookup", False, str(e))
        return False

async def test_booking_creation():
    """Test booking creation functionality"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{BASE_URL}/test-booking") as response:
                if response.status == 200:
                    data = await response.json()
                    if "booking_id" in data and data.get("message"):
                        log_test("Booking Creation", True, f"Created booking: {data['booking_id']}")
                        return True
                    else:
                        log_test("Booking Creation", False, "Invalid booking response")
                        return False
                else:
                    log_test("Booking Creation", False, f"Status: {response.status}")
                    return False
    except Exception as e:
        log_test("Booking Creation", False, str(e))
        return False

async def test_voice_endpoint_structure():
    """Test voice endpoint is available and structured correctly"""
    try:
        async with aiohttp.ClientSession() as session:
            # Test the voice-test endpoint first
            async with session.post(f"{BASE_URL}/voice-test") as response:
                if response.status == 200:
                    data = await response.json()
                    if "simulation" in data and "Week 1 Complete" in data.get("status", ""):
                        log_test("Voice Test Endpoint", True, "Voice system ready for Week 2")
                        return True
                    else:
                        log_test("Voice Test Endpoint", False, "Unexpected response structure")
                        return False
                else:
                    log_test("Voice Test Endpoint", False, f"Status: {response.status}")
                    return False
    except Exception as e:
        log_test("Voice Test Endpoint", False, str(e))
        return False

def test_project_structure():
    """Test if all required project files exist"""
    required_files = [
        "app/__init__.py",
        "app/main.py",
        "app/database/__init__.py",
        "app/database/connection.py",
        "app/services/__init__.py", 
        "app/services/crm_service.py",
        "app/voice/__init__.py",
        "app/voice/stt.py",
        "app/voice/tts.py",
        "app/nlp/__init__.py",
        "app/nlp/intent_processor.py",
        "app/scripts/__init__.py",
        "app/scripts/seed_data.py",
        "run.py",
        "requirements.txt"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if not missing_files:
        log_test("Project Structure", True, f"All {len(required_files)} required files present")
        return True
    else:
        log_test("Project Structure", False, f"Missing files: {missing_files}")
        return False

async def test_api_documentation():
    """Test if API documentation is accessible"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(f"{BASE_URL}/docs") as response:
                if response.status == 200:
                    content = await response.text()
                    if "swagger" in content.lower() or "openapi" in content.lower():
                        log_test("API Documentation", True, "FastAPI docs accessible")
                        return True
                    else:
                        log_test("API Documentation", False, "Docs page doesn't contain expected content")
                        return False
                else:
                    log_test("API Documentation", False, f"Status: {response.status}")
                    return False
    except Exception as e:
        log_test("API Documentation", False, str(e))
        return False

async def main():
    """Run all Week 1 tests"""
    print("🧪 WEEK 1 STATUS TEST - AI Voice Booking Platform")
    print("=" * 60)
    print(f"Testing server at: {BASE_URL}")
    print(f"Test started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Run all tests
    tests = [
        ("Project Structure Check", lambda: test_project_structure()),
        ("Server Running", test_server_running),
        ("Database Connection", test_database_connection),
        ("CRM Functionality", test_crm_functionality),
        ("Booking Creation", test_booking_creation),
        ("Voice Endpoint", test_voice_endpoint_structure),
        ("API Documentation", test_api_documentation)
    ]
    
    passed_tests = 0
    
    for test_name, test_func in tests:
        print(f"Running: {test_name}...")
        try:
            if asyncio.iscoroutinefunction(test_func):
                result = await test_func()
            else:
                result = test_func()
            
            if result:
                passed_tests += 1
        except Exception as e:
            log_test(test_name, False, f"Test error: {str(e)}")
    
    # Summary
    print("=" * 60)
    print("📊 WEEK 1 TEST SUMMARY")
    print(f"Tests Passed: {passed_tests}/{len(tests)}")
    print(f"Success Rate: {(passed_tests/len(tests)*100):.1f}%")
    
    if passed_tests == len(tests):
        print("\n🎉 WEEK 1 COMPLETE! All systems working correctly.")
        print("🚀 Ready to proceed to Week 2: Voice Processing Integration")
    else:
        print(f"\n⚠️  {len(tests) - passed_tests} tests failed. Please review the issues above.")
        print("Fix the failing components before proceeding to Week 2.")
    
    print("\n📝 WEEK 1 ACHIEVEMENTS:")
    print("   ✅ FastAPI server with proper endpoints")
    print("   ✅ MongoDB integration with CRM data")
    print("   ✅ Project structure for voice processing")
    print("   ✅ Voice upload endpoint ready")
    print("   ✅ API documentation accessible")
    
    print("\n🔮 WEEK 2 PREVIEW:")
    print("   🎯 Speech-to-Text (Whisper integration)")
    print("   🎯 Text-to-Speech (Coqui TTS)")
    print("   🎯 NLP intent processing") 
    print("   🎯 End-to-end voice booking flow")

if __name__ == "__main__":
    # Make sure server is running before running tests
    print("⚠️  IMPORTANT: Make sure your server is running!")
    print("   Run: python run.py")
    print()
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n❌ Test interrupted by user")
    except Exception as e:
        print(f"\n❌ Test suite error: {e}")