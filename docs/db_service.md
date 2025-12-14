# Overview 
* Directly using ORM and not writing a wrapper around it 
    - doubt that we'll ever use a different one 
## Class Structure (just doing Spring)
* Config: internal operations for each provider
* Model: db objects 
* Repository: query provider

### Config 
#### Data
* POOL_SIZE 
* CONNECTION_URL (format: `<user>:<password>@<host>:<port>/<url-path>`)
    * HOST 
    * USER 
    * PASSWORD 
    * PORT 
#### Function 
* get_pool_size: int
* get_connection_url: str

### Model 
* Fully an ORM-based represenation of what we're doing 
* Nothing generic about this 

### DTO 
* common reference for db object in the application

### Mapper 
* Takes Model objects 
    - converts to and from DTO versions 

### Repository 
* ORM-based logic using model 
* defined interface:
    - Model or Dto
        - functions suffixed with "_raw"
            - return model 
        - functions wihtout raw suffix
            - return DTO 
            - conversion handled by Mapper objects 
        - not always expected that a "_raw" function exists 
            - as they should be private or protected 
                - probably most often protected
    - internal helper
        - 

#### Overview 
* Need: 