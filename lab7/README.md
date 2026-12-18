# Cloud Lab 7 Submission — API Gateway and DynamoDB

Copy this template to `cc-lab-YOUR_ID/lab7/README.md` in your own repository. Follow [the instructions](lab7-instruction.md). Put your screenshots in `lab7/images/` and your three scripts in `lab7/`.

- **Student name:** SARITH Seyla
- **Student ID:** e20221116
- **Learner Lab user name:** Sarith-Seyla
- **Date completed:** 18/12/2026

---

## 1. DynamoDB table

![Fruits table](images/01-dynamodb-table.png)

## 2. Table items

![Items in the Fruits table](images/02-dynamodb-items.png)

## 3. REST API resources

![API resources and methods](images/03-api-resources.png)

## 4. GET mapping template

![GET mapping template](images/04-get-mapping-template.png)

## 5. POST /fruit

![POST request](images/05-post-request.png)

## 6. GET /fruit/{name}

![GET request](images/06-get-request.png)

## 7. Stage and Invoke URL

![Stage v1](images/07-stage.png)

## Scripts

- [populate_table.py](populate_table.py)
- [get_fruit.py](get_fruit.py)
- [add_fruit.py](add_fruit.py)

---

## Questions

1. `Apple / Red` and `Apple / Green` are two separate items. Why does DynamoDB accept two items with the same `Name`?
2. Your API's `GET` method sends a `POST` request to DynamoDB. Explain why.
3. What does a mapping template do? Use your GET template as the example: where does each value come from?
4. What happened when you called `GET /fruit/Apple` **without** the `color` parameter? Why?
5. This API has no server and no Lambda function. Name one advantage and one limit of integrating API Gateway directly with DynamoDB.

## Answers

1. DynamoDB uses `Name` and `Color` together as the key. The two apples have different colors, so both can be stored.

2. The client sends `GET`, and API Gateway sends `POST` because DynamoDB uses `POST` for `GetItem` reads.

3. The template builds the JSON for DynamoDB. It sets the table to `Fruits`, takes `Name` from the URL path and `Color` from `?color=...`. `S` means string.

4. The API returned `200 OK` with a `ValidationException`. DynamoDB rejected the request because `Color` was empty.

5. There is no Lambda function to write or maintain. Each request can run only one DynamoDB action.

## Clean up

- [x] `FruitsAPI` deleted.
- [x] `Fruits` table deleted.