---
style: plain
---

## get_db {doc}
Connect to the application's configured database. The connection
    is unique for each request and will be reused if this is called
    again.
    

## close_db {doc}
If this request connected to the database, close the
    connection.
    

## init_db {doc}
Clear existing data and create new tables.

## init_db_command {doc}
Clear existing data and create new tables.

## init_app {doc}
Register database functions with the Flask app. This is called by
    the application factory.
    
