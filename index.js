document.addEventListener("DOMContentLoaded", function () {
  const sourceSelect = document.getElementById("source");
  const destinationSelect = document.getElementById("destination");
  const shiftSelect = document.getElementById("shift");
  const findRouteButton = document.getElementById("find-route-button");

  const cities = [
    "New Delhi", "Mumbai", "Bangalore", "Kolkata", "Chennai", "Hyderabad",
    "Ahmedabad", "Pune", "Jaipur", "Surat", "Lucknow", "Kanpur", "Indore",
    "Patna", "Varanasi", "Chandigarh", "Dehradun"
  ];

  cities.forEach(city => {
    const sourceOption = document.createElement("option");
    sourceOption.value = city;
    sourceOption.textContent = city;
    sourceSelect.appendChild(sourceOption);

    const destinationOption = document.createElement("option");
    destinationOption.value = city;
    destinationOption.textContent = city;
    destinationSelect.appendChild(destinationOption);
  });

  findRouteButton.addEventListener("click", function () {
    const source = sourceSelect.value;
    const destination = destinationSelect.value;
    const shift = shiftSelect.value || "Evening"; // default shift

    if (!source || !destination || !shift) {
      alert("Please select source, destination, and shift.");
      return;
    }
    if (source === destination) {
      alert("Source and destination cannot be the same.");
      return;
    }

    fetch("http://localhost:5000/get-path", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ source, destination, shift })
    })
      .then(response => response.json())
      .then(data => {
        if (data.error) {
          alert(data.error);
          return;
        }
        if (data.message) {
          alert(data.message);
          return;
        }
        // Access best_path fields
        const bestPath = data.best_path;
        const url = new URL("result.html", window.location.origin);
        url.searchParams.set("source", data.source);
        url.searchParams.set("destination", data.destination);
        url.searchParams.set("shift", data.shift);
        url.searchParams.set("algorithm", bestPath.algorithm);
        url.searchParams.set("distance", bestPath.total_distance);
        url.searchParams.set("time", bestPath.total_time);
        url.searchParams.set("cost", bestPath.total_cost);
        url.searchParams.set("path", bestPath.path.join(","));
        window.location.href = url;
      })
      .catch(error => {
        console.error("Error:", error);
        alert("An error occurred while fetching the route.");
      });
  });
});
