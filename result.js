document.addEventListener('DOMContentLoaded', function () {
    const params = new URLSearchParams(window.location.search);

    // Fill in the text content (without algorithm)
    document.getElementById('source-result').textContent = params.get('source') || 'N/A';
    document.getElementById('destination-result').textContent = params.get('destination') || 'N/A';
    document.getElementById('distance-result').textContent = params.get('distance') || 'N/A';
    document.getElementById('time-result').textContent = params.get('time') || 'N/A';
    document.getElementById('cost-result').textContent = params.get('cost') || 'N/A';

    // Removed algorithm-result line completely — no display, no touch

    // Parse edge list and draw graph
    const edgesRaw = params.get('edges');
    if (edgesRaw) {
        try {
            const edges = JSON.parse(decodeURIComponent(edgesRaw));
            drawGraph(edges);
        } catch (e) {
            console.error("Error parsing graph edges:", e);
        }
    }
});

function drawGraph(edges) {
    const container = document.getElementById('graph-container');

    const nodesSet = new Set();
    edges.forEach(edge => {
        nodesSet.add(edge.from);
        nodesSet.add(edge.to);
    });

    const nodes = Array.from(nodesSet).map((id, index) => ({
        id,
        label: id,
        color: "#ffa500",
        font: { size: 18, color: "#000" }
    }));

    const links = edges.map(edge => ({
        from: edge.from,
        to: edge.to,
        label: `${edge.distance}km\n${edge.time}min\n₹${edge.cost}`,
        arrows: 'to',
        font: { align: 'middle' },
        color: { color: "#0077cc" }
    }));

    const data = {
        nodes: new vis.DataSet(nodes),
        edges: new vis.DataSet(links)
    };

    const options = {
        layout: {
            improvedLayout: true
        },
        physics: {
            stabilization: true
        }
    };

    new vis.Network(container, data, options);
}
