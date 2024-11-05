# Meet4Real-group2

## Cloning the repository

To clone this repository, run the following command:

```bash
git clone https://gitlab.com/milosptr/HUGB_24_G_2.git
cd HUGB_24_G_2
```

---

## API Documentation

The API documentation can be found under the `docs` folder in the root of the repository as [API_DOCS.md](docs/API_DOCS.md)

---

## Git Commands

Under the `docs` folder in the root of the repository, you can find some useful git commands to manage your repository: [GIT_COMMANDS.md](docs/GIT_COMMANDS.md)

---

## Python Setup

Make sure you're in the root of the repository where the `requirements.txt` file is located:

```bash
.
└── meet4real-group2  <-- HERE
    ├── README.md
    ├── docs
    ├── issue-creator.py
    ├── plantuml.puml
    ├── requirements.txt
    ├── src
    └── venv
```

If you don't have a virtual environment, you can create one by running the following command:

```bash
python3 -m venv venv
```

Then you need to activate the virtual environment.

- **On Windows:**

  ```bash
  venv\Scripts\activate
  ```

- **On macOS/Linux:**

  ```bash
  source venv/bin/activate
  ```

Install all the required packages:

```bash
pip install -r requirements.txt
```

---
## Environment Variables
If you don't have a `.env` file in the root of the repository, you can create one by running the following command:

```bash
touch .env
```

Then you need to add the following environment variables to the `.env` file:

```bash
API_KEY="42b52a439d144b2fb757804eeb55a7e6"
```

> ⚠️ This API_KEY is used for Geoapify API.
You can get your own API key by signing up at [Geoapify](https://www.geoapify.com/)


---

## Running the Application

To run the Flask application, ensure you have followed the Python setup instructions above and activated your virtual environment.

Then, navigate to the directory where `server.py` is located:

```bash
cd src/app/server
```

Run the application using the following command:

```bash
python3 server.py
```

This will start the Flask development server with debug mode enabled.

Alternatively, you can run the application from the root directory using the `FLASK_APP` environment variable.

- **On macOS/Linux:**

  ```bash
  export FLASK_APP=src/app/server/server.py
  export FLASK_ENV=development
  flask run
  ```

- **On Windows (Command Prompt):**

  ```bash
  set FLASK_APP=src\app\server\server.py
  set FLASK_ENV=development
  flask run
  ```

- **On Windows (PowerShell):**

  ```powershell
  $env:FLASK_APP = "src/app/server/server.py"
  $env:FLASK_ENV = "development"
  flask run
  ```

By default, the application will be accessible at `http://127.0.0.1:5000/`.

---

## Running the Tests

> ⚠️ If you don't have a virtual environment, read the Python setup section for instructions on how to create one. ⚠️

To run the tests, use the following command:

```bash
python3 -m unittest discover -v
```

To check the coverage of the tests, first install the `coverage` package if you haven't already:

```bash
pip install coverage
```

Then, run the tests with coverage:

```bash
coverage run -m unittest discover -v
```

To see the coverage report:

```bash
coverage report
```

🚨 To check which lines are not covered by tests, you can run:

```bash
coverage report -m
```

To generate an HTML coverage report:

```bash
coverage html
```

You can then open `htmlcov/index.html` in your browser to view the detailed coverage report.
