import re
import pandas as pd
from urllib.parse import urlparse

class URLFeatureExtractor:
    def __init__(self):
        self.columns = [
            "having_IP_Address","URL_Length","Shortining_Service","having_At_Symbol",
            "double_slash_redirecting","Prefix_Suffix","having_Sub_Domain","SSLfinal_State",
            "Domain_registeration_length","Favicon","port","HTTPS_token","Request_URL",
            "URL_of_Anchor","Links_in_tags","SFH","Submitting_to_email","Abnormal_URL",
            "Redirect","on_mouseover","RightClick","popUpWidnow","Iframe","age_of_domain",
            "DNSRecord","web_traffic","Page_Rank","Google_Index","Links_pointing_to_page",
            "Statistical_report"
        ]

    def extract_features(self, url: str) -> pd.DataFrame:
        features = {}
        for col in self.columns:
            features[col] = 1 # Default to safe (1 in this dataset)

        parsed_url = urlparse(url)
        hostname = parsed_url.hostname or ""
        path = parsed_url.path or ""

        # 1. IP Address
        ip_pattern = r"((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)"
        if re.search(ip_pattern, hostname) or "0x" in hostname:
            features["having_IP_Address"] = -1
        else:
            features["having_IP_Address"] = 1

        # 2. URL Length
        url_len = len(url)
        if url_len < 54:
            features["URL_Length"] = 1
        elif url_len >= 54 and url_len <= 75:
            features["URL_Length"] = 0
        else:
            features["URL_Length"] = -1

        # 3. Shortening Service
        shortening_pattern = r"(bit\.ly|goo\.gl|shorte\.st|go2l\.ink|x\.co|ow\.ly|t\.co|tinyurl|tr\.im|is\.gd|cli\.gs|yfrog\.com|migre\.me|ff\.im|tiny\.cc|url4\.eu|twit\.ac|su\.pr|twurl\.nl|snipurl\.com|short\.to|BudURL\.com|ping\.fm|post\.ly|Just\.as|bkite\.com|snip\.li|fig\.sh|loopt\.us|doiop\.com|short\.ie|kl\.am|wp\.me|rubyurl\.com|om\.ly|to\.ly|bit\.do|t\.co|lnkd\.in|db\.tt|qr\.ae|adf\.ly|goo\.gl|bitly\.com|cur\.lv|tinyurl\.com|ow\.ly|bit\.ly|ity\.im|q\.gs|is\.gd|po\.st|bc\.vc|twitthis\.com|u\.to|j\.mp|buzurl\.com|cutt\.us|u\.bb|yourls\.org|x\.co|prettylinkpro\.com|scrnch\.me|filoops\.info|vzturl\.com|qr\.net|1url\.com|tweez\.me|v\.gd|tr\.im|link\.zip\.net)"
        if re.search(shortening_pattern, url):
            features["Shortining_Service"] = -1
        else:
            features["Shortining_Service"] = 1

        # 4. At Symbol
        if "@" in url:
            features["having_At_Symbol"] = -1
        else:
            features["having_At_Symbol"] = 1

        # 5. Double Slash Redirect
        if url.rfind("//") > 7:
            features["double_slash_redirecting"] = -1
        else:
            features["double_slash_redirecting"] = 1

        # 6. Prefix-Suffix (Dash in domain)
        if "-" in hostname:
            features["Prefix_Suffix"] = -1
        else:
            features["Prefix_Suffix"] = 1

        # 7. Sub Domains
        dots = hostname.count(".")
        if dots <= 2: # 1 or 2 dots (including TLD) is usually legitimate
            features["having_Sub_Domain"] = 1
        elif dots == 3:
            features["having_Sub_Domain"] = 0
        else:
            features["having_Sub_Domain"] = -1

        # 8. SSL Final State (Simplified: check for https)
        if parsed_url.scheme == "https":
            features["SSLfinal_State"] = 1
        else:
            features["SSLfinal_State"] = -1
        
        # 9. HTTPS Token
        if "https" in hostname: # Suspicious if 'https' is in the domain name
            features["HTTPS_token"] = -1
        else:
            features["HTTPS_token"] = 1
            
        # 10. Abnormal URL (Hostname not in URL)
        features["Abnormal_URL"] = 1

        # 11. Domain registration length
        # Heuristic: suspicious domains often registered for 1 year
        trusted_tlds = [".org", ".gov", ".edu", ".mil"]
        if any(hostname.endswith(tld) for tld in trusted_tlds):
            features["Domain_registeration_length"] = 1
        else:
            features["Domain_registeration_length"] = -1

        # 12. URL of Anchor
        # Heuristic: phishing sites often have many anchors pointing to same page or #
        # We'll check if URL contains sensitive path keywords
        sensitive_keywords = ["login", "signin", "verification", "secure", "account", "update", "bank", "paypal", "ebay", "amazon"]
        if any(keyword in url.lower() for keyword in sensitive_keywords):
            features["URL_of_Anchor"] = -1
            features["SFH"] = -1
        else:
            features["URL_of_Anchor"] = 1
            features["SFH"] = 1

        # 13. Links in tags
        features["Links_in_tags"] = 0 # Neutral

        # 14. web_traffic
        # Heuristic: popular domains have high traffic
        popular_sites = ["google", "facebook", "twitter", "linkedin", "apple", "microsoft", "amazon", "netflix", "python", "github"]
        if any(site in hostname.lower() for site in popular_sites):
            features["web_traffic"] = 1
            features["Page_Rank"] = 1
        else:
            features["web_traffic"] = -1
            features["Page_Rank"] = -1
        
        # 18. Result (Not a feature, just in case)
        if "Result" in features:
            del features["Result"]
            
        return pd.DataFrame([features], columns=self.columns)
