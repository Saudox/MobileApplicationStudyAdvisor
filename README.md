# Smart Study Advisor

If you've passed Mathematics 1, you can take Linear Algebra. Differential Equations also needs Mathematics 2. Keeping track of those chains is the reason we built this planner for Computer and Systems Engineering at Alexandria University.

Mark courses as complete in the Flutter app to see your progress, eligible courses and recommendations. The app saves your selections on the device. Django passes them to [the Prolog rules](advisor.pl) when you ask for advice.

## Start the API

Install SWI-Prolog and Python, then run these commands in a virtual environment from the repository root.

```sh
python -m pip install -r requirements.txt
python manage.py runserver
```

Open [the API docs](http://127.0.0.1:8000/api/docs/) or try a request.

```sh
curl -H 'Content-Type: application/json' \
  -d '{"completed":["math1"]}' \
  http://127.0.0.1:8000/api/advisor/eligible/
```

Look for `linear_algebra` in the response. The API loads the catalog from Prolog, so there's no database to initialize.

## Start the app

With Flutter installed, open a second terminal.

```sh
cd smart_study_advisor
flutter pub get
flutter run -d chrome
```

The client connects to localhost on port 8000. It uses `10.0.2.2` on an Android emulator.

Run `python manage.py test advisor` from the root to check the API and `flutter test` from the client directory to check the dashboard.

## Optional chat

Set `GROQ_API_KEY` in the server environment before starting Django to enable chat. Chat sends the question, interests and course context to Groq. The course list, eligibility checks and recommendations work without a key.

The default server settings are for local development. Set a stable `DJANGO_SECRET_KEY` if you run multiple server processes.
