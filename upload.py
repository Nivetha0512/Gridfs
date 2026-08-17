from pymongo import MongoClient
import gridfs
client=MongoClient("mongodb://localhost:27017/")
db=client["file_upload"]
upload=db["upload"]
fs=gridfs.GridFSBucket(db)
with open("fake_resume.txt","rb") as f:
    upload_stream=fs.open_upload_stream("resume.txt",metadata={"name":"Ravi","department":"CS"})
    upload_stream.write(f.read())
    upload_stream.close()
    print(f"uploaded file id:{upload_stream._id}")
with open("retrieved_resume.txt","wb") as f:
    fs.download_to_stream_by_name("resume.txt",f)
for file in db["fs.files"].find():
    print(file["length"])

