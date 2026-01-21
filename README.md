# FastAPI Service

## Project overview

This project is objected to simulate API server for website. In this project, we will be using FastAPI. It's an API based on OpenAPI written in Python and showing the UI and Swagger UI. FastAPI is developed to ensure fast and easy-to-code API.

---

## Objective

- Implement FastAPI in a server
- Write a bash script to automate the operation using system service
- Allow other machines to access the server

---

## How to operate

1. Extract the files from the provided zip file or clone from GitHub
2. Add execution permission to the script `config.sh`

``` bash
chmod +x config.sh
```

3. Run the script

``` bash
./config.sh
```

4. To access the web, click on the link in the terminal
5. To see the UI, add `docs` at the end of the link
6. To access from another machine, get the server's IP adress (must be on the same LAN), then input `http://{ip}:{port}/docs`