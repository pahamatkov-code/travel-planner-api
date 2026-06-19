\# MPV Travel Planner API 🚀



An asynchronous RESTful API designed for managing travel projects, collecting desired places to visit integrated with the \*\*Art Institute of Chicago API\*\*, and tracking journey completion status.



Built with \*\*FastAPI\*\*, \*\*SQLAlchemy 2.0\*\*, \*\*Pydantic v2\*\*, and fully containerized via \*\*Docker\*\*.



\---



\## 🛠️ Enforced Business Logic \& Validations



\- \*\*Strict Limits\*\*: A single travel project can contain a \*\*maximum of 10 places\*\*.

\- \*\*Data Integrity\*\*: Real-time verification via `httpx` with the third-party \*Art Institute of Chicago API\* before storing any place (`external\_id`).

\- \*\*No Duplicates\*\*: Prevention of adding the same external place to the same project more than once.

\- \*\*Safety Deletion Policy\*\*: A travel project \*\*cannot\*\* be removed from the system if \*\*any\*\* of its underlying places are already marked as `visited`.

\- \*\*Automation Rule\*\*: When all places within a project are marked as `visited`, the parent travel project is automatically updated and marked as `is\_completed = True`.



\---



\## ⚡ Quick Start (With Docker)



1\. \*\*Clone the repository:\*\*

&#x20;  ```bash

&#x20;  git clone https://github.com

&#x20;  cd mpv-automation-service

&#x20;  ```



2\. \*\*Run the application locally:\*\*

&#x20;  ```bash

&#x20;  docker-compose up --build

&#x20;  ```



3\. \*\*Access Interactive Documentation:\*\*

&#x20;  - \*\*Swagger UI:\*\* \[http://localhost:8000/docs](http://localhost:8000/docs)

&#x20;  - \*\*ReDoc:\*\* \[http://localhost:8000/redoc](http://localhost:8000/redoc)



\*Note: The SQLite database file (`travel\_planner.db`) will be automatically created inside the root directory upon startup.\*



\---



\## 📬 Postman Collection Testing



A complete Postman collection covering all endpoints and business rules is available in the root folder as `collection.json`.

To test:

1\. Open Postman -> Click \*\*Import\*\* -> Choose the `collection.json` file.

2\. Make sure your Docker container is actively running on `localhost:8000`.



\### Valid External IDs from Art Institute Chicago for rapid manual testing:

\- `12969` (Famous artwork data entry)

\- `27992` (Valid historical catalog item)



\---

Developed with engineering discipline by \*\*Pavel Matkovskyi\*\* (MPV Automation)



