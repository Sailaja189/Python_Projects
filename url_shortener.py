import hashlib
import time
from collections import defaultdict

class URLShortener:
    def __init__(self):
        self.url_map = {}
        self.reverse_map = {}
        self.expiry = {}
        self.analytics = defaultdict(int)
        self.rate_limit = defaultdict(list)
        self.rate_limit_window = 60
        self.rate_limit_max = 10
    
    def _generate_short(self, long_url):
        hash_obj = hashlib.md5(long_url.encode())
        return hash_obj.hexdigest()[:6]
    
    def shorten(self, long_url, expiry_seconds=None, user_ip=None):
        if user_ip and not self._check_rate_limit(user_ip):
            return None, "Rate limit exceeded"
        
        if long_url in self.reverse_map:
            return self.reverse_map[long_url], "Existing"
        
        short_code = self._generate_short(long_url)
        counter = 0
        while short_code in self.url_map:
            short_code = self._generate_short(long_url + str(counter))
            counter += 1
        
        self.url_map[short_code] = long_url
        self.reverse_map[long_url] = short_code
        
        if expiry_seconds:
            self.expiry[short_code] = time.time() + expiry_seconds
        
        return short_code, "Created"
    
    def expand(self, short_code):
        if short_code in self.expiry and time.time() > self.expiry[short_code]:
            self._delete(short_code)
            return None
        
        if short_code in self.url_map:
            self.analytics[short_code] += 1
            return self.url_map[short_code]
        
        return None
    
    def _delete(self, short_code):
        if short_code in self.url_map:
            long_url = self.url_map[short_code]
            del self.url_map[short_code]
            del self.reverse_map[long_url]
            if short_code in self.expiry:
                del self.expiry[short_code]
    
    def _check_rate_limit(self, user_ip):
        current_time = time.time()
        self.rate_limit[user_ip] = [t for t in self.rate_limit[user_ip] if current_time - t < self.rate_limit_window]
        
        if len(self.rate_limit[user_ip]) >= self.rate_limit_max:
            return False
        
        self.rate_limit[user_ip].append(current_time)
        return True
    
    def get_analytics(self, short_code):
        return self.analytics.get(short_code, 0)

if __name__ == "__main__":
    print("\n=== URL SHORTENER ===")
    shortener = URLShortener()
    
    while True:
        print("\n" + "="*40)
        print("1. Shorten URL")
        print("2. Expand Short URL")
        print("3. View Analytics")
        print("4. Exit")
        choice = input("Enter choice: ")
        
        if choice == '1':
            long_url = input("Enter long URL: ")
            user_ip = input("Enter your IP (optional): ") or None
            expiry = input("Expiry in seconds (optional): ")
            expiry_sec = int(expiry) if expiry else None
            
            short, status = shortener.shorten(long_url, expiry_sec, user_ip)
            if short:
                print(f"✓ Short URL: {short} ({status})")
            else:
                print(f"✗ {status}")
        elif choice == '2':
            short = input("Enter short code: ")
            long_url = shortener.expand(short)
            if long_url:
                print(f"✓ Original URL: {long_url}")
            else:
                print("✗ URL not found or expired")
        elif choice == '3':
            short = input("Enter short code: ")
            clicks = shortener.get_analytics(short)
            print(f"Total clicks: {clicks}")
        elif choice == '4':
            break
