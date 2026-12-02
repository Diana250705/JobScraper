import axios from "axios";

// URL del backend según el entorno de ejecución
const BASE_URL =
    import.meta.env.VITE_API_URL || "http://localhost:8000/api";

// Cliente Axios con URL base del backend
export const api = axios.create({
    baseURL: BASE_URL,
    timeout: 120000,
});

// Petición POST al endpoint de scraping
export async function scrapeJobs(searchParams, profile) {
    const { data } = await api.post("/scrape", {
        search: searchParams,
        profile,
    });
    return data;
}

// Comparación de ofertas laborales
export async function compareJobs(jobIds) {
    const { data } = await api.post("/compare", jobIds);
    return data;
}

// Limpiar resultados almacenados temporalmente
export async function clearCache() {
    const { data } = await api.delete("/cache");
    return data;
}
