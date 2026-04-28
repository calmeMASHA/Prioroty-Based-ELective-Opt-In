document.addEventListener("DOMContentLoaded", function() {
    function fetchSeats() {
        fetch('/electives/api/seats/')
            .then(response => response.json())
            .then(data => {
                document.querySelectorAll('.seat-counter').forEach(el => {
                    const courseId = el.getAttribute('data-course-id');
                    if(data[courseId] !== undefined) {
                        el.innerText = data[courseId];
                    }
                });
            })
            .catch(error => console.error('Error fetching seats:', error));
    }

    // Fetch immediately on load
    fetchSeats();
    
    // Poll every 5 seconds for real-time vibe
    setInterval(fetchSeats, 5000);
});
