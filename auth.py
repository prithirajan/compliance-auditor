"""
Authentication and Rate Limiting for Compliance Auditor API
"""
import jwt
import time
import redis
from functools import wraps
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
from fastapi import HTTPException, Depends, Request, Header
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import hashlib
import secrets
import asyncio
from dataclasses import dataclass

# Configuration
JWT_SECRET = "your-super-secret-jwt-key-change-this-in-production"
JWT_ALGORITHM = "HS256"
REDIS_URL = "redis://localhost:6379"

@dataclass
class UserPlan:
    """User subscription plan details"""
    name: str
    monthly_requests: int
    requests_per_minute: int
    price_monthly: float
    features: list

# Subscription Plans
PLANS = {
    "starter": UserPlan("Starter", 100, 5, 49.0, ["Basic analysis", "Email support"]),
    "professional": UserPlan("Professional", 1000, 20, 199.0, ["All frameworks", "Priority support", "API access"]),
    "enterprise": UserPlan("Enterprise", 10000, 100, 599.0, ["Unlimited analysis", "Custom frameworks", "24/7 support", "White-label"]),
    "premium": UserPlan("Premium", 50000, 500, 1999.0, ["Everything", "Custom deployment", "Dedicated support"])
}

class AuthManager:
    """Handles authentication and API key management"""
    
    def __init__(self):
        try:
            self.redis_client = redis.Redis.from_url(REDIS_URL, decode_responses=True)
            self.redis_available = True
        except:
            self.redis_available = False
            print("⚠️  Redis not available - using in-memory storage (not production ready)")
            self.memory_store = {}
    
    def generate_api_key(self, user_id: str, plan: str = "starter") -> str:
        """Generate a new API key for user"""
        # Generate secure random API key
        raw_key = f"{user_id}_{plan}_{secrets.token_urlsafe(32)}"
        api_key = f"ca_{hashlib.sha256(raw_key.encode()).hexdigest()[:24]}"
        
        # Store API key details
        key_data = {
            "user_id": user_id,
            "plan": plan,
            "created_at": datetime.utcnow().isoformat(),
            "monthly_usage": 0,
            "last_reset": datetime.utcnow().replace(day=1).isoformat()
        }
        
        if self.redis_available:
            self.redis_client.hmset(f"api_key:{api_key}", key_data)
        else:
            self.memory_store[f"api_key:{api_key}"] = key_data
        
        return api_key
    
    def validate_api_key(self, api_key: str) -> Optional[Dict[str, Any]]:
        """Validate API key and return user details"""
        if not api_key or not api_key.startswith("ca_"):
            return None
        
        try:
            if self.redis_available:
                key_data = self.redis_client.hgetall(f"api_key:{api_key}")
                if not key_data:
                    return None
            else:
                key_data = self.memory_store.get(f"api_key:{api_key}")
                if not key_data:
                    return None
            
            # Check if monthly usage needs reset
            last_reset = datetime.fromisoformat(key_data["last_reset"])
            current_month = datetime.utcnow().replace(day=1)
            
            if last_reset < current_month:
                key_data["monthly_usage"] = 0
                key_data["last_reset"] = current_month.isoformat()
                if self.redis_available:
                    self.redis_client.hmset(f"api_key:{api_key}", key_data)
                else:
                    self.memory_store[f"api_key:{api_key}"] = key_data
            
            return key_data
            
        except Exception as e:
            print(f"Error validating API key: {e}")
            return None
    
    def increment_usage(self, api_key: str) -> bool:
        """Increment usage counter for API key"""
        try:
            key_data = self.validate_api_key(api_key)
            if not key_data:
                return False
            
            current_usage = int(key_data.get("monthly_usage", 0))
            plan = PLANS.get(key_data["plan"])
            
            if not plan or current_usage >= plan.monthly_requests:
                return False
            
            key_data["monthly_usage"] = current_usage + 1
            
            if self.redis_available:
                self.redis_client.hmset(f"api_key:{api_key}", key_data)
            else:
                self.memory_store[f"api_key:{api_key}"] = key_data
            
            return True
            
        except Exception as e:
            print(f"Error incrementing usage: {e}")
            return False

class RateLimiter:
    """Rate limiting functionality"""
    
    def __init__(self, auth_manager: AuthManager):
        self.auth_manager = auth_manager
    
    def check_rate_limit(self, api_key: str, client_ip: str) -> bool:
        """Check if request is within rate limits"""
        key_data = self.auth_manager.validate_api_key(api_key)
        if not key_data:
            return False
        
        plan = PLANS.get(key_data["plan"])
        if not plan:
            return False
        
        # Rate limit key
        rate_key = f"rate_limit:{api_key}:{int(time.time() // 60)}"  # Per minute window
        
        try:
            if self.auth_manager.redis_available:
                current_requests = self.auth_manager.redis_client.get(rate_key) or 0
                current_requests = int(current_requests)
                
                if current_requests >= plan.requests_per_minute:
                    return False
                
                # Increment and set expiry
                self.auth_manager.redis_client.incr(rate_key)
                self.auth_manager.redis_client.expire(rate_key, 60)
                
            else:
                # Simple in-memory rate limiting (not production ready)
                current_requests = self.auth_manager.memory_store.get(rate_key, 0)
                if current_requests >= plan.requests_per_minute:
                    return False
                self.auth_manager.memory_store[rate_key] = current_requests + 1
            
            return True
            
        except Exception as e:
            print(f"Rate limit error: {e}")
            return True  # Allow request on error

# Global instances
auth_manager = AuthManager()
rate_limiter = RateLimiter(auth_manager)
security = HTTPBearer()

async def get_api_key(request: Request, authorization: Optional[str] = Header(None)) -> str:
    """Extract API key from request"""
    api_key = None
    
    # Check Authorization header
    if authorization and authorization.startswith("Bearer "):
        api_key = authorization.replace("Bearer ", "")
    
    # Check X-API-Key header
    api_key = api_key or request.headers.get("X-API-Key")
    
    # Check query parameter
    api_key = api_key or request.query_params.get("api_key")
    
    if not api_key:
        raise HTTPException(
            status_code=401,
            detail={
                "error": "API key required",
                "message": "Please provide your API key via Authorization header, X-API-Key header, or api_key query parameter",
                "signup_url": "https://compliance-ai.com/signup"
            }
        )
    
    return api_key

async def authenticate_user(request: Request, api_key: str = Depends(get_api_key)) -> Dict[str, Any]:
    """Authenticate user and check rate limits"""
    
    # Validate API key
    user_data = auth_manager.validate_api_key(api_key)
    if not user_data:
        raise HTTPException(
            status_code=401,
            detail={
                "error": "Invalid API key",
                "message": "The provided API key is invalid or has been revoked",
                "signup_url": "https://compliance-ai.com/signup"
            }
        )
    
    # Check rate limits
    client_ip = request.client.host
    if not rate_limiter.check_rate_limit(api_key, client_ip):
        plan = PLANS.get(user_data["plan"])
        raise HTTPException(
            status_code=429,
            detail={
                "error": "Rate limit exceeded",
                "message": f"You have exceeded the rate limit of {plan.requests_per_minute} requests per minute for the {plan.name} plan",
                "upgrade_url": "https://compliance-ai.com/upgrade"
            }
        )
    
    # Check monthly usage
    plan = PLANS.get(user_data["plan"])
    current_usage = int(user_data.get("monthly_usage", 0))
    
    if current_usage >= plan.monthly_requests:
        raise HTTPException(
            status_code=402,
            detail={
                "error": "Monthly limit exceeded",
                "message": f"You have reached your monthly limit of {plan.monthly_requests} requests for the {plan.name} plan",
                "current_usage": current_usage,
                "upgrade_url": "https://compliance-ai.com/upgrade"
            }
        )
    
    # Increment usage
    if not auth_manager.increment_usage(api_key):
        raise HTTPException(status_code=500, detail="Failed to track usage")
    
    # Add usage info to response
    user_data["usage_info"] = {
        "current_usage": current_usage + 1,
        "monthly_limit": plan.monthly_requests,
        "requests_remaining": plan.monthly_requests - (current_usage + 1),
        "rate_limit": plan.requests_per_minute,
        "plan": plan.name
    }
    
    return user_data

def create_jwt_token(user_data: Dict[str, Any]) -> str:
    """Create JWT token for user"""
    payload = {
        "user_id": user_data["user_id"],
        "plan": user_data["plan"],
        "exp": datetime.utcnow() + timedelta(hours=24),
        "iat": datetime.utcnow()
    }
    
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)

def verify_jwt_token(token: str) -> Optional[Dict[str, Any]]:
    """Verify JWT token"""
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

# Admin functions
def create_demo_api_keys():
    """Create demo API keys for testing"""
    demo_keys = {}
    
    for plan_name, plan in PLANS.items():
        api_key = auth_manager.generate_api_key(f"demo_user_{plan_name}", plan_name)
        demo_keys[plan_name] = api_key
        print(f"✅ Created {plan_name} API key: {api_key}")
    
    return demo_keys

if __name__ == "__main__":
    # Create demo API keys
    print("🔑 Creating Demo API Keys...")
    demo_keys = create_demo_api_keys()
    
    print("\n📋 Usage Examples:")
    for plan_name, api_key in demo_keys.items():
        plan = PLANS[plan_name]
        print(f"\n{plan.name} Plan (${plan.price_monthly}/month):")
        print(f"  API Key: {api_key}")
        print(f"  Monthly Requests: {plan.monthly_requests}")
        print(f"  Rate Limit: {plan.requests_per_minute}/minute")
        print(f"  curl -H 'X-API-Key: {api_key}' https://api.compliance-ai.com/analyze")