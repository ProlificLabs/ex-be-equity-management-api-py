# Setup
Before your interview make sure to clone this repo locally and get service running.
* Make sure to have `python` installed
* if you do not uou can install following steps below:
```
$ brew update
$ brew install python
open -e ~/.zprofile
``` 

```
export PATH="$(brew --prefix python)/libexec/bin:$PATH"
```

```
brew install pipenv
```

* Clone this repo
```
cd ex-be-equity-management-api-py
pipenv --python 3.13
pipenv shell
pipenv install --dev
```

* Run `python main.py`
* Check that terminal prints:
```
Starting Equity Management API on http://localhost:8080
INFO:     Started server process [1078]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8080 (Press CTRL+C to quit)
```
