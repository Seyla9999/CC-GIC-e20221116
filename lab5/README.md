# Cloud Lab 5 Submission — AWS Database Lab

Copy this template to `cc-lab-YOUR_ID/lab5/README.md` in your student repository. Follow [the lab instructions](lab5-instruction.md) and save your screenshots in `lab5/images/` with the file names below. This report is the single document that holds all your screenshots. Each heading labels the screenshot under it.

- **Student name:** SARITH Seyla
- **Student ID:** e20221116
- **Learner Lab user name:** SARITH_SEYLA
- **Date completed:** 30/11/2026

Make sure resource names, statuses and endpoints are readable in every screenshot. Never show your database passwords or the AWS access key, secret key or session token.

---

## 1. Security Group Rules

`aws-database-options-security-group` with its inbound rules (SSH port 22, Custom TCP ports 8000 and 5173) and its outbound rule.

![Security group rules](images/01-security-group.png)

## 2. EC2 Instance Running

`aws-database-options-lab-instance` in the **Running** state with `aws-database-options-security-group` attached.

![EC2 instance running](images/02-ec2-running.png)

## 3. S3 Bucket

Your `clab-imagestore-…` bucket with its public access settings and bucket policy visible.

![S3 bucket permissions](images/03-s3-bucket.png)

## 4. RDS DB Instance

`aws-dbo-sql` with the status **Available** and its endpoint visible.

![RDS DB instance](images/04-rds-sql.png)

## 5. Aurora DB Status

The `aws-dbo-aurora` cluster with the status **Available** and its writer and reader endpoints visible.

![Aurora DB status](images/05-aurora-cluster.png)

## 6. DynamoDB Table

The `posts` table with the status **Active** and its partition key `post_id` visible.

![DynamoDB table](images/06-dynamodb-table.png)

## 7. Application Configuration and Testing

The EC2 instance terminal after `npm start`, showing that the application started.

![Application started in the terminal](images/07-app-start.png)

The application running in your browser at `http://<Public_IP_of_EC2>:5173`, with the address bar visible.

![Application in the browser](images/08-app-browser.png)

## 8. Final Infrastructure

One collage of the resources you created: EC2 instance, security group, RDS and Aurora databases, DynamoDB table and S3 bucket.

![Final infrastructure](images/09-final-infrastructure.png)

## 9. Signup and Sample Post

The signup or login page and a sample post you created.

![Signup and sample post](images/10-signup-post.png)

## Errors and troubleshooting (optional)

Screenshots of any error messages you met, and what you did about them.

---

## Questions

1. Signup writes to the Aurora **writer** endpoint and login reads from the **reader** endpoint. Your cluster has no Aurora Replica. Which instance answers the reader endpoint, and why does the application still work?
2. A post is split between the `user_post` table in RDS and the `posts` table in DynamoDB. What does each one store, and how does `/get_posts` join them?
3. The post ID is the username followed by the time (`%H:%M:%S`). What happens if the same user publishes two posts in the same second, or on two different days at the same time?
4. Why does the post content go into DynamoDB instead of a SQL table, according to the lab's database design?
5. The `users` table stores the password exactly as the user typed it, and the S3 bucket allows anyone to read its objects. Name one risk of each choice.

## Clean up

- [ ] EC2 instance terminated and `aws-database-options-security-group` deleted.
- [ ] RDS instance `aws-dbo-sql` and Aurora cluster `aws-dbo-aurora` deleted.
- [ ] S3 bucket emptied and deleted.
- [ ] DynamoDB table `posts` deleted.




AURORA_WRITER_HOST='aws-dbo-aurora.cluster-cduq2g22wcng.us-east-1.rds.amazonaws.com'
AURORA_WRITER_PORT='3306'
AURORA_READER_HOST='aws-dbo-aurora.cluster-ro-cduq2g22wcng.us-east-1.rds.amazonaws.com'
AURORA_USER='admin'
AURORA_READER_PORT='3306'
AURORA_PASSWORD='admin123'
AURORA_DATABASE='educative_db'


SQL_DB='educative_db'
SQL_HOST='aws-dbo-sql.cduq2g22wcng.us-east-1.rds.amazonaws.com'
SQL_PORT='3306'
SQL_PASSWORD='admin123'
SQL_USER='admin'

ACCESS_KEY='<Your Access Key>'
SECRET_KEY='<Your Secret Key>'
SESSION_TOKEN='<Your Session Token>'


S3_BUCKET = 'clab-imagestore-237407128952'


from fastapi import FastAPI, Request, Response, HTTPException
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel
from typing import Optional
import mysql.connector
from fastapi.middleware.cors import CORSMiddleware

from datetime import datetime
import boto3
from typing import List
app = FastAPI()
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
session = boto3.Session(
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
    aws_session_token=SESSION_TOKEN,
    region_name='us-east-1'
)
s3 = boto3.client('s3', region_name='us-east-1', aws_access_key_id=ACCESS_KEY, aws_secret_access_key=SECRET_KEY, aws_session_token=SESSION_TOKEN)


# Initialize the DynamoDB resource
dynamodb = session.resource('dynamodb')
table = dynamodb.Table('posts')

class User(BaseModel):
    email: str
    username: str
    password: str

@app.post("/signup")
async def signup(request: Request, response: Response):
    data = await request.json()
    print(data)
    user = User(**data)
    print(user)

    try:
        # Insert the new user into the RDS database
        with mysql.connector.connect(
            user=AURORA_USER, password=AURORA_PASSWORD,
            host=AURORA_WRITER_HOST,
            database=AURORA_DATABASE
        ) as cnx:
            cursor = cnx.cursor()
            query = "INSERT INTO users (email, username, password) VALUES (%s, %s,%s)"
            values = (user.email, user.username, user.password)
            cursor.execute(query, values)
            cnx.commit()
        return JSONResponse(status_code=201, content={"message": "User created successfully"})
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": "Error creating user"})

@app.post("/create_post")
async def addposttodb(request: Request, response: Response):
    data = await request.form()
    print(data)
    title = data.get('title')
    username: str = data.get('name')
    post_content = data.get('content')

    try:
        media = data.get('media')
        print("the media is: ",media)
    except Exception as e:
        print(e)
        media = None

    current_time = datetime.now().strftime('%H:%M:%S')
    id = str(username) + str(current_time)

    try:
        # Insert the new user into the RDS database
        with mysql.connector.connect(
            user=SQL_USER, password=SQL_PASSWORD,
            host=SQL_HOST,
            database=SQL_DB
        ) as cnx:
            cursor = cnx.cursor()
            query = "INSERT INTO user_post (id, username) VALUES (%s,%s)"
            values = (id, username)
            cursor.execute(query, values)
            cnx.commit()
        if media !=None and media !='undefined':
            s3_key = f"posts/{id}/{media.filename}"
            s3.upload_fileobj(media.file, S3_BUCKET, s3_key)
            media_url = f"https://{S3_BUCKET}.s3.{dynamodb.meta.client.meta.region_name}.amazonaws.com/{s3_key}"
            dynamo_response = table.put_item(
                Item={
                    'post_id': id,
                    'title': title,
                    'content': post_content,
                    'media': media_url,
                }
            )
        else:
            dynamo_response = table.put_item(
                Item={
                    'post_id': id,
                    'title': title,
                    'content': post_content,
                }
            )
        print(dynamo_response)

        return JSONResponse(status_code=201, content={"message": f"Post created successfully: {id}"})
    except Exception as e:
        print(e)
        return JSONResponse(status_code=500, content={"message": "Error creating Post"})

@app.get("/get_posts", response_model=List[dict])
async def get_posts(request: Request, response: Response):
    try:
        # Connect to the RDS Aurora SQL database
        cnx = mysql.connector.connect(
            user=SQL_USER, password=SQL_PASSWORD,
            host=SQL_HOST, database=SQL_DB
        )
        cursor = cnx.cursor(dictionary=True)
        cursor.execute("SELECT id, username FROM user_post")
        sql_posts = cursor.fetchall()
        print(sql_posts)
        posts = []
        for sql_post in sql_posts:
            post_id = sql_post['id']
            # Fetch post content from DynamoDB
            response = table.get_item(Key={'post_id': post_id})
            if 'Item' in response:
                post_content = response['Item']
                post_content['username'] = sql_post['username']
                posts.append(post_content)
            else:
                raise HTTPException(status_code=404, detail=f"Post with ID {post_id} not found in DynamoDB")

        return posts
    except Exception as e:
        print(e)
        raise HTTPException(status_code=500, detail="Error fetching posts")
    finally:
        cursor.close()
        cnx.close()
@app.post("/login")
async def login(request: Request, response: Response):
    data = await request.json()
    print(data)
    email = data.get('email')
    password = data.get('password')

    try:
        # Query the user from the RDS database
        cnx = mysql.connector.connect(user=AURORA_USER, password=AURORA_PASSWORD,
                                      host=AURORA_READER_HOST,
                                      database=AURORA_DATABASE)
        cursor = cnx.cursor()
        query = "SELECT * FROM users WHERE email = %s AND password = %s"
        values = (email, password)
        cursor.execute(query, values)
        results = cursor.fetchall()
        cnx.close()
        print ("The results are: ",results)

        if len(results) == 0:
            return JSONResponse(status_code=401, content={"message": "Invalid username or password"})
        else:
            return JSONResponse(status_code=200, content={"message": results[0]}) #"Login successful"
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": "Error logging in user"})
@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/all")
def read_all():
    results = None
    try:
        # Query the user from the RDS database
        cnx = mysql.connector.connect(user=AURORA_USER, password=AURORA_PASSWORD,
                                      host=AURORA_READER_HOST,
                                      database=AURORA_DATABASE)
        cursor = cnx.cursor()
        query = "SELECT * FROM users"
        cursor.execute(query)
        results = cursor.fetchall()
        cnx.close()

        if len(results) == 0:
            return JSONResponse(status_code=401, content={"message": "Invalid"})
        else:
            return JSONResponse(status_code=200, content={"message": results})
    except Exception as e:
        return JSONResponse(status_code=500, content={"message": "Error"})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)