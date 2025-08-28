import requests
import json

def test_grok_api(api_key):
    """Test various Grok API endpoints to find the correct ones"""
    
    base_url = "https://api.x.ai/v1"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    print("🔍 Testing Grok API endpoints...")
    print("=" * 50)
    
    # Test 1: Get models
    print("\n1️⃣ Testing /models endpoint...")
    try:
        response = requests.get(f"{base_url}/models", headers=headers)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            print(f"   ✅ Success! Response: {response.json()}")
        else:
            print(f"   ❌ Failed: {response.text}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    # Test 2: Try to create conversation
    print("\n2️⃣ Testing /conversations endpoint...")
    try:
        data = {"model": "grok-beta"}
        response = requests.post(f"{base_url}/conversations", headers=headers, json=data)
        print(f"   Status: {response.status_code}")
        if response.status_code in [200, 201]:
            print(f"   ✅ Success! Response: {response.json()}")
        else:
            print(f"   ❌ Failed: {response.text}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    # Test 3: Try direct chat
    print("\n3️⃣ Testing /chat endpoint...")
    try:
        data = {"messages": [{"role": "user", "content": "Hello"}], "model": "grok-beta"}
        response = requests.post(f"{base_url}/chat", headers=headers, json=data)
        print(f"   Status: {response.status_code}")
        if response.status_code in [200, 201]:
            print(f"   ✅ Success! Response: {response.json()}")
        else:
            print(f"   ❌ Failed: {response.text}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    # Test 4: Try alternative chat endpoint
    print("\n4️⃣ Testing /chat/completions endpoint...")
    try:
        data = {"messages": [{"role": "user", "content": "Hello"}], "model": "grok-beta"}
        response = requests.post(f"{base_url}/chat/completions", headers=headers, json=data)
        print(f"   Status: {response.status_code}")
        if response.status_code in [200, 201]:
            print(f"   ✅ Success! Response: {response.json()}")
        else:
            print(f"   ❌ Failed: {response.text}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    # Test 5: Try completions endpoint
    print("\n5️⃣ Testing /completions endpoint...")
    try:
        data = {"prompt": "Hello", "model": "grok-beta"}
        response = requests.post(f"{base_url}/completions", headers=headers, json=data)
        print(f"   Status: {response.status_code}")
        if response.status_code in [200, 201]:
            print(f"   ✅ Success! Response: {response.json()}")
        else:
            print(f"   ❌ Failed: {response.text}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    # Test 6: Check if API is accessible at all
    print("\n6️⃣ Testing basic API accessibility...")
    try:
        response = requests.get(f"{base_url}/", headers=headers)
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.text[:200]}...")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    
    print("\n" + "=" * 50)
    print("🎯 API Test Complete!")
    print("\n💡 Based on the results above:")
    print("• If you see 401 errors: Your API key is invalid or expired")
    print("• If you see 404 errors: The endpoint doesn't exist")
    print("• If you see 403 errors: You don't have access to that endpoint")
    print("• If you see 200/201: The endpoint works!")

def main():
    print("🤖 GROK API TESTER")
    print("=" * 40)
    
    api_key = input("Enter your Grok API key: ").strip()
    
    if not api_key:
        print("❌ API key is required!")
        return
    
    test_grok_api(api_key)

if __name__ == "__main__":
    main()
