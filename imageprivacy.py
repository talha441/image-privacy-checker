#!/usr/bin/env python3
import argparse,json,pathlib,sys
def analyze_bytes(data):
    text=data[:200000].decode("latin1","ignore");checks={"exif":b"Exif" in data[:100000],"gps":"GPS" in text,"camera_make":any(x in text for x in ("Canon","Nikon","Samsung","Apple","Xiaomi","HUAWEI")),"software":"Adobe" in text or "Photoshop" in text}
    risk=sum([30 if checks["exif"] else 0,50 if checks["gps"] else 0,10 if checks["camera_make"] else 0])
    return {"risk_score":min(100,risk),"level":"High privacy risk" if risk>=50 else "Some metadata" if risk else "No obvious EXIF metadata","checks":checks,"advice":"Remove EXIF metadata before posting publicly, especially GPS location." if risk else "Still check the photo content itself before sharing."}
def main():
    a=argparse.ArgumentParser();a.add_argument("image");x=a.parse_args();r={"file":x.image,**analyze_bytes(pathlib.Path(x.image).read_bytes())};print(json.dumps(r,indent=2));return 0
if __name__=="__main__":sys.exit(main())
