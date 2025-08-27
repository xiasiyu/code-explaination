# automation_test_god


## development
### prerequisites
- python3.9
- poetry

### install poetry
```
curl -sSL https://install.python-poetry.org | python3 -
```
Add Poetry to your PATH


### install all dependencies
```
make install
```

### run unit tests
```
make test
```

### run integration tests
```
make integration_tests
```


## run project
- step1: copy .env.example to .env
- step2: set your own environment variables in .env
  - `OPENAI_API_KEY`: required
- step3: run project
    ```
    make run
    ```

