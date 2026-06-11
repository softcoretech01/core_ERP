import urllib.request
import urllib.error

def run():
    url = "http://127.0.0.1:8000/AR/getARBook?customer_id=1&orgid=1&branchid=1&from_date=2026-04-01&to_date=2026-06-10"
    print(f"Requesting {url}...")
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=5) as response:
            print(f"Status Code: {response.getcode()}")
            body = response.read().decode('utf-8')
            print(f"Response: {body[:1000]}")
    except urllib.error.HTTPError as e:
        print(f"HTTPError: {e.code} - {e.reason}")
        try:
            print(f"Details: {e.read().decode('utf-8')}")
        except Exception:
            pass
    except Exception as e:
        print(f"Other Error: {type(e)} - {e}")

if __name__ == "__main__":
    run()
