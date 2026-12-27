async function toggleAction(url, countElementId, btnElement) {
  const res = await fetch(url, {
    method: "POST",
    headers: { "X-CSRFToken": document.querySelector("[name=csrfmiddlewaretoken]").value }
  });
  const data = await res.json();
  document.getElementById(countElementId).innerText = data.count;
  btnElement.innerText = data.active ? "Unlike" : "Like"; // or "Unfollow" / "Follow"
}
