async function run() {
    const q = document.getElementById("q").value;

    const res = await fetch("http://127.0.0.1:5000/query?q=" + q);
    const data = await res.json();

    document.getElementById("out").innerText =
        JSON.stringify(data, null, 2);

    if (data.chart) {
        document.getElementById("img").src = data.chart;
    }
}