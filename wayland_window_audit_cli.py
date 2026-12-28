def main():
 import os,json
 print(json.dumps(dict(session=os.getenv("XDG_SESSION_TYPE"),desktop=os.getenv("XDG_CURRENT_DESKTOP"))))
if __name__=="__main__": main()
