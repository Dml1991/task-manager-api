
console.log("JavaScript connected successfully");

// Get the task form
const taskForm = document.getElementById("task-form");

// Get the task list container
const taskList = document.getElementById("task-list");

// Get form title and submit button
const formTitle = document.getElementById("form-title");
const submitButton = document.getElementById("submit-button");

// Get cancel button
const cancelButton = document.getElementById("cancel-button");

// Store the task currently being edited
let editingTaskId = null;

// Store the tasks loaded from the API
let currentTasks = [];

// Reset the form and editing state
function resetForm() {
    // Clear the form fields
    taskForm.reset();

    // Reset editing state
    editingTaskId = null;

    // Restore the original form title and button
    formTitle.textContent = "New Task";
    submitButton.textContent = "Create Task";

    // Hide the cancel button
    cancelButton.hidden = true;
}

// API URL
const API_URL = "http://127.0.0.1:8000/tasks";

// Load tasks from the API
function loadTasks() {
    fetch(API_URL)
        .then((response) => {
            // Check if the HTTP response is successful
            if (!response.ok) {
                throw new Error(`HTTP error! Status: ${response.status}`);
            }

            return response.json();
        })
        .then((tasks) => {
            console.log("Tasks loaded:", tasks);

            // Display tasks on the page
            displayTasks(tasks);
        })
        .catch((error) => {
            console.error("Error loading tasks:", error);
        });
}

// Display tasks on the page
function displayTasks(tasks) {
    // Store the current tasks
    currentTasks = tasks;

    // Clear the task list
    taskList.innerHTML = "";

    // Loop through all tasks
    tasks.forEach((task) => {
        // Create a new task card
        const taskCard = document.createElement("article");

        if (task.completed) {
            taskCard.classList.add("completed-task");
        }

        taskCard.classList.add("task-card");

        // Create task title
        const titleElement = document.createElement("h3");
        titleElement.textContent = task.title;

        // Create task description
        const descriptionElement = document.createElement("p");
        descriptionElement.textContent = task.description;

        // Create task priority
        const priorityElement = document.createElement("p");
        priorityElement.classList.add(
            "task-priority",
            `priority-${task.priority.toLowerCase()}`
        );
        priorityElement.textContent = `Priority: ${task.priority}`;

        // Create task status
        const statusElement = document.createElement("p");
        statusElement.textContent = `Status: ${task.completed ? "Completed" : "Pending"}`;

        // Create complete button
        const completeButton = document.createElement("button");
        completeButton.classList.add("complete-button");
        completeButton.dataset.id = task.id;
        completeButton.textContent = task.completed
            ? "Completed"
            : "Complete task";

        // Create delete button
        const deleteButton = document.createElement("button");
        deleteButton.classList.add("delete-button");
        deleteButton.dataset.id = task.id;
        deleteButton.textContent = "Delete task";

        // Create edit button
        const editButton = document.createElement("button");
        editButton.classList.add("edit-button");
        editButton.dataset.id = task.id;
        editButton.textContent = "Edit task";

        // Add all elements to the task card
        taskCard.append(
            titleElement,
            descriptionElement,
            priorityElement,
            statusElement,
            completeButton,
            deleteButton,
            editButton
        );

        // Add the card to the task list
        taskList.appendChild(taskCard);
    });
}

// Listen for clicks on task buttons
taskList.addEventListener("click", function(event) {
    // CHECK IF THE CLICKED ELEMENT IS AN EDIT BUTTON
    if (event.target.classList.contains("edit-button")) {
        // Get the task ID
        const taskId = Number(event.target.dataset.id);

        // Find the selected task
        const task = currentTasks.find((task) => task.id === taskId);

        // Check if the task exists
        if (task) {
            // Fill the form with task data
            document.getElementById("title").value = task.title;
            document.getElementById("description").value = task.description;
            document.getElementById("priority").value = task.priority;

            // Store the task ID
            editingTaskId = task.id;

            // Change the form title and button text
            formTitle.textContent = "Edit Task";
            submitButton.textContent = "Update Task";

            // Show the cancel button
            cancelButton.hidden = false;
        }
    }

    // CHECK IF THE CLICKED ELEMENT IS A COMPLETE BUTTON
    if (event.target.classList.contains("complete-button")) {
        // Get the task ID
        const taskId = event.target.dataset.id;

        // Send a request to complete the task
        fetch(`${API_URL}/${taskId}/complete`, {
            method: "PUT"
        })
            .then((response) => {
                // Check if the HTTP response is successful
                if (!response.ok) {
                    throw new Error(`HTTP error! Status: ${response.status}`);
                }

                return response.json();
            })
            .then((data) => {
                console.log("Task completed:", data);

                // Reload tasks from the API
                loadTasks();
            })
            .catch((error) => {
                console.error("Error completing task:", error);
            });
    }

    // CHECK IF THE CLICKED ELEMENT IS A DELETE BUTTON
    if (event.target.classList.contains("delete-button")) {
        // Get the task ID
        const taskId = event.target.dataset.id;

        // Send a request to delete the task
        fetch(`${API_URL}/${taskId}`, {
            method: "DELETE"
        })
            .then((response) => {
                // Check if the HTTP response is successful
                if (!response.ok) {
                    throw new Error(`HTTP error! Status: ${response.status}`);
                }

                return response.json();
            })
            .then((data) => {
                console.log("Task deleted:", data);

                // Reload tasks from the API
                loadTasks();
            })
            .catch((error) => {
                console.error("Error deleting task:", error);
            });
    }
});

// Listen for form submission
taskForm.addEventListener("submit", function(event) {
    event.preventDefault();

    // Get form values
    const title = document.getElementById("title").value;
    const description = document.getElementById("description").value;
    const priority = document.getElementById("priority").value;

    // Prepare task data
    const taskData = {
        title: title,
        description: description,
        priority: priority
    };

    // Determine whether to create or update a task
    const isEditing = editingTaskId !== null;

    const url = isEditing
        ? `${API_URL}/${editingTaskId}`
        : API_URL;

    const method = isEditing ? "PATCH" : "POST";

    // Send task data to the API
    fetch(url, {
        method: method,
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(taskData)
    })
        .then((response) => {
            // Check if the HTTP response is successful
            if (!response.ok) {
                throw new Error(`HTTP error! Status: ${response.status}`);
            }

            return response.json();
        })
        .then((data) => {
            console.log("Task saved:", data);

            // Reset the form
            resetForm();

            // Reload tasks from the API
            loadTasks();
        })
        .catch((error) => {
            console.error("Error saving task:", error);
        });
});

// Listen for cancel button click
cancelButton.addEventListener("click", function() {
    // Reset the form
    resetForm();
});

// Execute the function
loadTasks();
