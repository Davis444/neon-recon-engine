# AI Research Platform Backend

This is the backend component of the AI Research Platform, built using FastAPI. The backend is responsible for processing submitted URLs and providing the necessary data to the frontend.

## Project Structure

- `app/main.py`: Entry point for the FastAPI application.
- `app/api/routes.py`: Defines the API routes for processing submitted URLs.
- `app/services/url_processor.py`: Contains the logic for processing URLs, including scraping and summarizing content.
- `app/models/schemas.py`: Defines the Pydantic models used for request and response validation.

## Installation

To install the required dependencies, run:

```
pip install -r requirements.txt
```

## Running the Application

To start the FastAPI application, use the following command:

```
uvicorn app.main:app --reload
```

The application will be available at `http://127.0.0.1:8000`.

## API Endpoints

- **POST /api/submit-url**: Submits a URL for processing. Expects a JSON body with the URL to be processed.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.