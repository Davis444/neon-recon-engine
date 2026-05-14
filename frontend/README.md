# AI Research Platform Frontend

This is the frontend part of the AI Research Platform, built using Next.js. The application allows users to submit URLs for processing and displays the results.

## Features

- **URL Submission**: Users can input URLs through a user-friendly form.
- **Results Display**: After submission, the application shows the processed results returned from the backend.

## Project Structure

```
frontend
├── src
│   ├── app
│   │   ├── layout.tsx          # Defines the layout for the application
│   │   ├── page.tsx            # Main entry point for the homepage
│   │   └── api
│   │       └── submit-url
│   │           └── route.ts     # API route for submitting URLs
│   ├── components
│   │   ├── UrlSubmissionForm.tsx # Component for URL submission
│   │   └── ResultsDisplay.tsx    # Component for displaying results
│   ├── types
│   │   └── index.ts              # TypeScript types and interfaces
│   └── lib
│       └── api.ts                # Functions for API calls
├── package.json                   # npm configuration file
├── tsconfig.json                  # TypeScript configuration file
└── next.config.js                 # Next.js configuration file
```

## Getting Started

1. **Install Dependencies**: Run `npm install` to install the required packages.
2. **Run the Development Server**: Use `npm run dev` to start the application in development mode.
3. **Access the Application**: Open your browser and navigate to `http://localhost:3000` to view the application.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.