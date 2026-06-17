import tldextract

def generate_manipulated_urls(original_url):
    ext = tldextract.extract(original_url)
    domain = ext.domain
    suffix = ext.suffix

    manipulated_urls = [
        original_url.replace(domain, domain.replace('o', '0')),
        f"https://login.{domain}.{suffix}/sensitive",
        f"https://www.{domain}.{suffix}/paypal/login"
    ]
    return manipulated_urls[0] # Returning first for consistency
