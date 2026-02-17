# Booking Site - Demo Application 

## Description
This is a simple flight booking demo application where you can book a flight and browse the available bookings. The application is built with Django, as I wanted to provide a complete solution with a simple frontend and database.

**Note:** If we already have a database and a React frontend and only need a simple microservice, FastAPI would be a more suitable and lightweight solution.
**Note:** Dummy data from the assignment email was used and loaded into the database using the `seed_flights` management command.

## Usage
If you would like to use the application, please follow the steps below.

### Virtual Environment
All required packages are installed in the application's virtual environment. You can activate it with the following command:
```bash
source venv/bin/activate
```

**Note:** You have to be in the folder that contains the venv directory.

### Run the Application
To run the application, use the following command:
```bash
python manage.py runserver
```
*(Use `python3` instead of `python` if needed, depending on your system.)*

After this, the application will be available at `http://localhost:8000`

**Note:** You have to be in the backend application's folder (e.g.: `[folder of the unpacked zip file]/Booker`)


## Endpoints
| Endpoint                        |                        Behavior                                 |
|---------------------------------|-----------------------------------------------------------------|
| /                               | User can book a flight                                          |
| /select/                        | Get all bookings                                                |
| /select/\<name\>                | Get all bookings of the selected passenger                      |
| /select/departure/\<airport\>   | Get all bookings where the departure is the selected airport    |
| /select/arrival/\<airport\>     | Get all bookings where the arrival is the selected airport      |
| /select/follow/\<ap.\>/\<ap.\>/ | Get all bookings where these airports follow each other         |

## Testing
The solution was tested by manual integration tests, covering the following cases:

1. Create a new booking.
2. Get all bookings.
3. Get all bookings of a specific passenger. Tested with both a single booking and multiple bookings available.
4. Get all bookings where the departure is a selected airport. Tested with both a single booking and multiple bookings available.
5. Get all bookings where the arrival is a selected airport. Tested with both a single booking and multiple bookings available.
6. Get all bookings where two airports follow each other sequentially.
