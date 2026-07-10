const API_URL = "/api/courses";

let editingCourseId = null;

// ------------------------------
// Fetch and display all courses
// ------------------------------
async function fetchCourses() {

    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Unable to fetch courses.");
        }

        const courses = await response.json();

        displayCourses(courses);

    } catch (error) {

        console.error(error);

        document.getElementById("courseList").innerHTML =
            "<p>Unable to load courses.</p>";
    }
}

// ------------------------------
// Display Courses
// ------------------------------
function displayCourses(courses){

    const courseList=document.getElementById("courseList");

    courseList.innerHTML="";

    let completed=0;
    let progress=0;
    let notStarted=0;

    if(courses.length===0){

        courseList.innerHTML="<h3>No Courses Yet 📚</h3>";

    }

    courses.forEach(course=>{

        let badge="";
        let badgeClass="";

        if(course.status==="Completed"){
            completed++;
            badge="Completed";
            badgeClass="completed";
        }

        else if(course.status==="In Progress"){
            progress++;
            badge="In Progress";
            badgeClass="progress";
        }

        else{
            notStarted++;
            badge="Not Started";
            badgeClass="notstarted";
        }

        courseList.innerHTML+=`

        <div class="course-card">

            <h3>${course.name}</h3>

            <p>${course.description}</p>

            <p><strong>Target:</strong> ${course.target_date}</p>

            <span class="status ${badgeClass}">
                ${badge}
            </span>

            <div class="actions">

                <button
                class="edit-btn"
                onclick="editCourse(${course.id})">
                Edit
                </button>

                <button
                class="delete-btn"
                onclick="deleteCourse(${course.id})">
                Delete
                </button>

            </div>

        </div>

        `;

    });

    document.getElementById("totalCourses").textContent=courses.length;
    document.getElementById("completedCourses").textContent=completed;
    document.getElementById("progressCourses").textContent=progress;
    document.getElementById("notStartedCourses").textContent=notStarted;

}

// ------------------------------
// Add / Update Course
// ------------------------------
document.getElementById("courseForm").addEventListener("submit", async function (event) {

    event.preventDefault();

    const course = {

        name: document.getElementById("name").value,

        description: document.getElementById("description").value,

        target_date: document.getElementById("target_date").value,

        status: document.getElementById("status").value

    };

    let response;

    try {

        if (editingCourseId === null) {

            response = await fetch(API_URL, {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(course)

            });

        }

        else {

            response = await fetch(`${API_URL}/${editingCourseId}`, {

                method: "PUT",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(course)

            });

        }

        if (!response.ok) {

            alert("Operation failed.");

            return;

        }

        document.getElementById("courseForm").reset();

        editingCourseId = null;

        document.querySelector("#courseForm button").textContent =
            "Add Course";

        fetchCourses();

    }

    catch (error) {

        console.error(error);

    }

});

// ------------------------------
// Edit Course
// ------------------------------
async function editCourse(id) {

    try {

        const response = await fetch(`${API_URL}/${id}`);

        if (!response.ok) {

            alert("Unable to load course.");

            return;

        }

        const course = await response.json();

        document.getElementById("name").value =
            course.name;

        document.getElementById("description").value =
            course.description;

        document.getElementById("target_date").value =
            course.target_date;

        document.getElementById("status").value =
            course.status;

        editingCourseId = id;

        document.querySelector("#courseForm button").textContent =
            "Update Course";

        window.scrollTo({
            top: 0,
            behavior: "smooth"
        });

    }

    catch (error) {

        console.error(error);

    }

}

// ------------------------------
// Delete Course
// ------------------------------
async function deleteCourse(id) {

    const confirmDelete =
        confirm("Are you sure you want to delete this course?");

    if (!confirmDelete) {
        return;
    }

    try {

        const response = await fetch(`${API_URL}/${id}`, {

            method: "DELETE"

        });

        if (!response.ok) {

            alert("Delete failed.");

            return;

        }

        fetchCourses();

    }

    catch (error) {

        console.error(error);

    }

}

// ------------------------------
// Initial Load
// ------------------------------
fetchCourses();