
from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import render, redirect

def home(request):
    return HttpResponse("Welcome to my Website")

def hobbies(request):
    return HttpResponse("My hobbies are playing cricket")

def education(request):
    return HttpResponse("My education details")

def goals(request):
    return HttpResponse("My goal is to be a Software Engineer")


# fucntions for dynamic urls
def BlogData(request, blogid):
    return HttpResponse(f"Student ID is: {blogid}")

def profile(request, Std_Name):
    return HttpResponse(f"Student name is: {Std_Name}")

def my_intro(request):
    name = "Hasrat Ali"
    age = 22
    city = "Gilgit"
    qualification = "BS Computer Science"
    language = "Python"

    return HttpResponse(
        f"My Name is {name}\n "
        f"My Age is {age}\n "
        f"My City is {city}\n "
        f"My Qualification is {qualification}\n "
        f"My Favourite Programming Language is {language}"
    )

def Myone(request):

    info = {
        "name" : "Hasrat Ali",
        "Age" : "23",
        "Dept" : "SCET",
        "Sem" : "7th",
        "Games": [
                {"game": "Chess","type": "Indoor","players": 2}
            ]
    }
    return render(request,"Index.html",info)


#================================ HOME PAGE =======================================

def std_data(request):

    data = {

        "Name": "Hasrat Ali",
        "ID": "ABCD1234",
        "Class": "4th",
        "Section": "B",
        "Roll": "123",
        "Academic_Year": "2025",
        "Gender": "Male",
        "Religion": "Islam",
        "Blood": "A+",

        "games": ["Cricket", "Football", "Vollyball", "Tennis"],

        "Students": [
            
            {"name": "Ali", "id": "ST101", "class": "9th", "section": "A", "age": 15, "gender": "Male"},

            {"name": "Ahmed", "id": "ST102", "class": "10th", "section": "B", "age": 16, "gender": "Male"},

            {"name": "Sara", "id": "ST103", "class": "11th", "section": "A", "age": 16, "gender": "Female"},

            {"name": "Ayesha", "id": "ST104", "class": "12th", "section": "C", "age": 17, "gender": "Female"}

        ],

        # Marksheet Data
        "Marksheet": [

            { "name": "Ali", "id": "ST101", "qualification": "9th Class", "obtained_marks": 400, "total_marks": 500 },

            { "name": "Ahmed", "id": "ST102", "qualification": "10th Class", "obtained_marks": 352, "total_marks": 500 },

            { "name": "Sara", "id": "ST103", "qualification": "11th Class", "obtained_marks": 450, "total_marks": 500 },

            { "name": "Ayesha", "id": "ST104", "qualification": "12th Class", "obtained_marks": 255, "total_marks": 500}

        ],

        # Subjects
        "Subjects": [
            {"subject": "Mathematics", "teacher": "Mr. Ahmed", "room": "101"},

            {"subject": "English", "teacher": "Ms. Fatima", "room": "102"},
            
            {"subject": "Computer Science", "teacher": "Mr. Ali", "room": "103"},

            {"subject": "Physics", "teacher": "Mr. Hassan", "room": "104"},
            
            {"subject": "Chemistry", "teacher": "Ms. Ayesha", "room": "105"}
        ],

        "marks" : [30, 40, 89, 96, 67, 56],

    }

    return render(request, "home.html", data)


#================================== CONTACT PAGE ==========================================

def contact(request):

    if request.method == 'POST':

        # Get data from the contact form
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        Number = request.POST.get('phone')


        # Store submitted data in session
        values = {
            'name': name,
            'email': email,
            'message': message,
            'Ph_no' : Number
        }
        request.session['contact_data'] = values

        # Redirect to Success page
        return redirect('contact_success')

    # Display Contact page
    return render(request, 'contact.html')


#=================================== CONTACT SUCCESS PAGE =========================================

def contact_success(request):
    data = request.session.get('contact_data')

    # If nothing was submitted, go back to the contact form
    if not data:
        return redirect('contact')

    return render(request, 'success.html', {'data': data, 'form_type': 'contact'})


#====================================== REGISTRATION PAGE ======================================

def register(request):

    if request.method == 'POST':

        # Get data from the registration form
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        name = request.POST.get('username')
        email = request.POST.get('email')
        number = request.POST.get('phone')
        gender = request.POST.get('gender')
        password = request.POST.get('password')
        confirm_pass = request.POST.get('confirm_password')
        checkbox = request.POST.get('terms')

        if password != confirm_pass:
            error = "Passwords do not match. Please try again."
            return render(request, 'Registration.html', {'error': error})

        # Store submitted data in session (without password)
        values = {
            'first_name': first_name,
            'last_name': last_name,
            'username': name,
            'email': email,
            'phone': number,
            'gender': gender,
            'terms_accepted': checkbox == 'accepted'
        }
        request.session['register_data'] = values

        # Redirect to Success page
        return redirect('register_success')

    # Display Registration page
    return render(request, 'Registration.html')


#=================================== REGISTRATION SUCCESS PAGE =========================================

def register_success(request):
    data = request.session.get('register_data')

    # If nothing was submitted, go back to the registration form
    if not data:
        return redirect('register')

    return render(request, 'Register_success.html', {'data': data})


#===================================== ABOUT US PAGE =======================================

def about(request):
    return render(request, 'about.html')


#===================================== SERVICES PAGE =======================================

def services(request):
    return render(request, 'Service.html')

#===================================== Student data page =======================================

students = [
    {
        "id": 1,
        "name": "Ali Ahmed",
        "roll_number": "STU001",
        "course": "Computer Science",
        "semester": "5th Semester",
        "age": 21,
        "email": "ali@example.com",
        "phone": "03001234567",
        "address": "Gilgit, Pakistan",
        "gender": "Male",
        "hobbies": "Reading, Coding, Cricket",
        "bio": "Ali is a passionate computer science student interested in web development."
    },
    {
        "id": 2,
        "name": "Sara Khan",
        "roll_number": "STU002",
        "course": "Software Engineering",
        "semester": "4th Semester",
        "age": 20,
        "email": "sara@example.com",
        "phone": "03001234568",
        "address": "Hunza, Pakistan",
        "gender": "Female",
        "hobbies": "Designing, Reading, Photography",
        "bio": "Sara enjoys designing user-friendly applications."
    },
    {
        "id": 3,
        "name": "Ahmed Ali",
        "roll_number": "STU003",
        "course": "Information Technology",
        "semester": "6th Semester",
        "age": 22,
        "email": "ahmed@example.com",
        "phone": "03001234569",
        "address": "Skardu, Pakistan",
        "gender": "Male",
        "hobbies": "Football, Gaming, Programming",
        "bio": "Ahmed is interested in networking and information technology."
    },
    {
        "id": 4,
        "name": "Ayesha Noor",
        "roll_number": "STU004",
        "course": "Computer Science",
        "semester": "3rd Semester",
        "age": 19,
        "email": "ayesha@example.com",
        "phone": "03001234570",
        "address": "Danyore, Pakistan",
        "gender": "Female",
        "hobbies": "Painting, Writing, Reading",
        "bio": "Ayesha loves learning new technologies and solving problems."
    },
    {
        "id": 5,
        "name": "Usman Khan",
        "roll_number": "STU005",
        "course": "Software Engineering",
        "semester": "7th Semester",
        "age": 23,
        "email": "usman@example.com",
        "phone": "03001234571",
        "address": "Gilgit, Pakistan",
        "gender": "Male",
        "hobbies": "Cricket, Traveling, Coding",
        "bio": "Usman is focused on backend development and software projects."
    }
]


#===================================== Students list page =======================================

def students_list(request):
    return render(request, "student_list.html", {
        "students": students
    })


#===================================== Individual student detail page =======================================

def student_detail(request, student_id):
    student = next(
        (student for student in students if student["id"] == student_id),
        None
    )

    if student is None:
        from django.http import Http404
        raise Http404("Student not found")

    return render(request, "student_detail.html", {
        "student": student
    })


#===================================== Dashboard =======================================

def dashboard(request):
    return render(request, 'dashboard.html', {
        'students': students
    })