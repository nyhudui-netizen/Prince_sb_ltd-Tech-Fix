document.addEventListener("DOMContentLoaded", () => {
  const yr = document.getElementById("year")
  if (yr) yr.textContent = new Date().getFullYear()
})

function validateForm() {
  let name = document.getElementById("name").value.trim()
  let email = document.getElementById("email").value.trim()
  let msg = document.getElementById("message").value.trim()

  if (!name || !email || !msg) {
    alert("Please fill in all fields before submitting.")
    return false
  }

  alert("Thanks " + name + ", we’ll reply soon!")
  return true
}
