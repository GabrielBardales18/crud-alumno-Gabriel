const API_URL = '/api/alumnos';

const form = document.getElementById('alumno-form');
const nombreInput = document.getElementById('nombre');
const apellidoInput = document.getElementById('apellido');
const edadInput = document.getElementById('edad');
const idInput = document.getElementById('alumno-id');
const alumnosBody = document.getElementById('alumnos-body');

form.addEventListener('submit', async (e) => {
    e.preventDefault();

    const alumno = {
        nombre: nombreInput.value,
        apellido: apellidoInput.value,
        edad: parseInt(edadInput.value)
    };

    const id = idInput.value;

    if (id) {
        // Actualizar
        await fetch(`${API_URL}/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(alumno)
        });
    } else {
        // Crear
        await fetch(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(alumno)
        });
    }

    form.reset();
    loadAlumnos();
});

async function loadAlumnos() {
    const res = await fetch(API_URL);
    const alumnos = await res.json();

    alumnosBody.innerHTML = '';
    alumnos.forEach(a => {
        const row = document.createElement('tr');

        row.innerHTML = `
            <td>${a.id}</td>
            <td>${a.nombre}</td>
            <td>${a.apellido}</td>
            <td>${a.edad}</td>
            <td>
                <button onclick="editAlumno(${a.id}, '${a.nombre}', '${a.apellido}', ${a.edad})">Editar</button>
                <button onclick="deleteAlumno(${a.id})">Eliminar</button>
            </td>
        `;

        alumnosBody.appendChild(row);
    });
}

function editAlumno(id, nombre, apellido, edad) {
    idInput.value = id;
    nombreInput.value = nombre;
    apellidoInput.value = apellido;
    edadInput.value = edad;
}

async function deleteAlumno(id) {
    if (confirm('¿Seguro que quieres eliminar este alumno?')) {
        await fetch(`${API_URL}/${id}`, { method: 'DELETE' });
        loadAlumnos();
    }
}

// Cargar al iniciar
loadAlumnos();
