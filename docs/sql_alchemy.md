# Sources 
* (Official Tutorial)[https://docs.sqlalchemy.org/en/20/tutorial/index.html#unified-tutorial]

# Overview 
## `Engine`
* NOTE: ONLY ONE SHOULD EXIST FOR A SINGLE APPLICATION
* Driving actual connection to db
    - "Connects a Pool and Dialect together to provide a source of database connectivity and behavior."
    - i.e., orchestrates:
        1. connection pool 
        2. dialect (sql dialect/db type)
* Created with: `create_engine()`
* (Configuration details)[https://docs.sqlalchemy.org/en/20/core/engines.html]

### Creating an Engine
```python
from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg2://scott:tiger@localhost:5432/mydatabase")
```

#### What Happens 
* Connection pool (`Pool`) created 
    - "DBAPI connection at localhost:5432 when a connection request is first received."
    - i.e., `Engine.connect()` and `Engine.begin()` not called 
        - UNTIL a request is first sent
        - i.e., "lazy initialization behavior"
* `Dialect` object created 
    - not much mentioned in main tutorial 
    - REVIEW: (Main docs)[https://docs.sqlalchemy.org/en/20/dialects/]

## `Session`
* "Object Persistance Mechanism" 
    - representation of actual db session (as expected)

#### Code Notes 
* (Method Spec)[https://docs.sqlalchemy.org/en/20/core/engines.html#database-urls]
* (URL spec)[https://www.ietf.org/rfc/rfc1738.txt]
* (Creating URLs Dynamicall)[https://docs.sqlalchemy.org/en/20/core/engines.html#creating-urls-programmatically]
* (Supported Databases)[https://docs.sqlalchemy.org/en/20/core/engines.html#postgresql]
* (Mocking)[https://docs.sqlalchemy.org/en/20/core/engines.html#sqlalchemy.create_mock_engine]

## `Connection`
* (Main docs)[https://docs.sqlalchemy.org/en/20/core/connections.html#sqlalchemy.engine.Connection]
* Represents DB-API connection
* IMPORTANT: Transactions are automatically rolled back unless explicitly committed 

### Example
```python
from sqlalchemy import text

with engine.connect() as conn:
    result = conn.execute(text("select 'hello world'"))
    print(result.all())
```

#### Committing Changes 
```python
with engine.connect() as conn:
    conn.execute(text("CREATE TABLE some_table (x int, y int)"))
    conn.execute(
        text("INSERT INTO some_table (x, y) VALUES (:x, :y)"),
        [{"x": 1, "y": 1}, {"x": 2, "y": 4}],
    )
    conn.commit()
```

## `Result`
* (Main docs)[https://docs.sqlalchemy.org/en/20/core/connections.html#sqlalchemy.engine.Result]
* IMPORTANT: results must be closed 
    - in the same way that a session needs to be??
    - seems like it ^
    - recommended to use a context manager 

### Context Manager Example 
```python 
from sqlalchemy import create_engine, text

engine = create_engine("your_database_url_here")

with engine.connect() as connection:
    result = connection.execute(text("SELECT * FROM my_table"))
    # Use the result object within this block
    for row in result:
        print(row)
    # The result and connection are automatically closed/returned to pool when exiting the 'with' block
```

# General Functions 
* (Check Version)[https://docs.sqlalchemy.org/en/20/tutorial/index.html#version-check]
* (Creating Connection)[https://docs.sqlalchemy.org/en/20/tutorial/engine.html#establishing-connectivity-the-engine]


# Surprises
## Transactions 
* By default: 
    - commits are manual 
    - intent: 
        - offer explicit control 
    - configuration:
        - `autocommit`
        - ```
            from sqlalchemy import create_engine
            from sqlalchemy.engine import IsolationLevel

            engine_autocommit = create_engine(
                "your_database_url",
                isolation_level=IsolationLevel.AUTOCOMMIT
            )
        ```
    - 