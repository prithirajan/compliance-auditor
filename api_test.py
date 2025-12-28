#!/usr/bin/env python3
"""
API Test Script - Tests REST API endpoints
"""
import requests
import json
import time
import threading
import subprocess
import sys

def start_api_server():
    """Start the API server in background"""
    try:
        # Start the API server
        process = subprocess.Popen([
            sys.executable, "api.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Wait for server to start
        time.sleep(3)
        return process
    except Exception as e:
        print(f"Error starting API server: {e}")
        return None

def test_api_endpoints():
    """Test all API endpoints"""
    base_url = "http://localhost:8000"
    
    print("🌐 TESTING REST API ENDPOINTS")
    print("=" * 40)
    
    try:
        # Test 1: Health Check
        print("\n1. Testing Health Check...")
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            print("   ✅ Health check passed")
        else:
            print(f"   ❌ Health check failed: {response.status_code}")
        
        # Test 2: List Frameworks
        print("\n2. Testing Frameworks Endpoint...")
        response = requests.get(f"{base_url}/frameworks", timeout=5)
        if response.status_code == 200:
            frameworks = response.json()
            print("   ✅ Frameworks endpoint working")
            print(f"   📋 Available: {list(frameworks['frameworks'].keys())}")
        else:
            print(f"   ❌ Frameworks endpoint failed: {response.status_code}")
        
        # Test 3: Sample Analysis
        print("\n3. Testing Sample Analysis...")
        response = requests.get(f"{base_url}/analyze/sample/SOC2", timeout=10)
        if response.status_code == 200:
            result = response.json()
            print("   ✅ Sample analysis working")
            print(f"   📊 Sample Risk: {result['analysis']['risk_score']}/100")
        else:
            print(f"   ❌ Sample analysis failed: {response.status_code}")
        
        # Test 4: Policy Analysis
        print("\n4. Testing Policy Analysis...")
        test_data = {
            "policy_text": "Security policy with multi-factor authentication and encryption",
            "framework": "SOC2"
        }
        response = requests.post(
            f"{base_url}/analyze", 
            json=test_data, 
            timeout=10
        )
        if response.status_code == 200:
            result = response.json()
            print("   ✅ Policy analysis working")
            print(f"   📊 Risk Score: {result['risk_score']}/100")
            print(f"   🎯 Audit Ready: {result['audit_readiness']}")
        else:
            print(f"   ❌ Policy analysis failed: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("   ❌ Cannot connect to API server")
        print("   💡 Make sure to run 'python api.py' first")
    except Exception as e:
        print(f"   ❌ API test error: {e}")

if __name__ == "__main__":
    print("To test the API manually:")
    print("1. Run: python api.py")
    print("2. Visit: http://localhost:8000/docs")
    print("3. Test endpoints interactively")
    print("\nOr run this script to test programmatically")
    
    # Uncomment to test automatically (requires starting server first)
    # test_api_endpoints()