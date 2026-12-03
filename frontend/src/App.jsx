
import { useEffect, useState } from 'react';

export default function App() {
    const [cultivos, setCultivos] = useState([]);
    const [Nombre_cultivo, setNombre_cultivo] = useState('');
    const [Area_cultivo, setArea_cultivo] = useState('');
    const [Descripcion, setDescripcion] = useState('');
    const [Cantidad_semillas, setCantidad_semillas] = useState('');

    async function cargaCultivos() {
        const respuesta = await fetch('/api/cultivos');
        const datos = await respuesta.json();
        setCultivos(datos);
    }

    useEffect(() => {
        cargaCultivos();
    }, []);

    return (
        <div>
            <h1>Gestor de cultivos</h1>
        </div>
    );
}
