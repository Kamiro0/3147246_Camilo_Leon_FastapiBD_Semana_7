# Semana 7 – Optimización y Escalabilidad de APIs

👤 **Desarrollador:** [Tu Nombre Aquí]  
📧 **Email:** [tu-correo@users.noreply.github.com]  

🔒 **Privacidad:** Correo configurado de forma privada según las recomendaciones de GitHub  
📅 **Fecha de creación:** 2025-09-28  
📂 **Ruta del proyecto:** `/c/Users/Aprendiz/ficha-3147246/semana-7`  
💻 **Equipo de trabajo:** BOGDFPCGMP5669  

---

## 🔧 Configuración en el entorno local

Este proyecto de la semana 7 se enfoca en la **optimización de rendimiento y escalabilidad** de APIs desarrolladas con FastAPI.  

- Entorno virtual dedicado: `venv-semana7/`  
- Configuración de dependencias separadas: librerías específicas para Redis, optimización de DB y monitoreo  
- Uso de variables de entorno: `.env` para credenciales de Redis y base de datos  

---

## 🚀 Instalación y ejecución

1. **Activar el entorno virtual**  
   ```bash
   source venv-semana7/bin/activate
Instalar las dependencias

bash
Copiar código
pip install -r requirements.txt
Ejecutar el servidor de desarrollo

bash
Copiar código
uvicorn main:app --reload --port 8000
Configurar Redis (para caching)

Instalar Redis en local o usar Docker:

bash
Copiar código
docker run -d -p 6379:6379 redis
📚 Contenido de la Semana 7
Redis Caching (23-redis-caching-ficha-3147246.md)

Implementación de caché en endpoints de lectura intensiva.

Reducción de latencia y carga en la base de datos.

Optimización de Base de Datos (24-database-optimization-ficha-3147246.md)

Uso de índices para acelerar consultas.

Query profiling y normalización de tablas.

Middleware – Rate Limiting (25-middleware-rate-limiting-ficha-3147246.md)

Protección contra abuso de endpoints.

Implementación de límites por usuario/cliente.

Monitoreo y Profiling (26-monitoring-profiling-ficha-3147246.md)

Integración con herramientas de métricas.

Análisis de rendimiento de endpoints críticos.

📝 Notas del desarrollador
Git configurado de forma local para este proyecto (no afecta a otros repositorios).

Variables sensibles (claves, tokens, DSN de BD) gestionadas con .env.

Redis se usa como servicio externo, configurable tanto en local como en nube.

Middleware implementado para reforzar seguridad y evitar sobrecarga.

🛠️ Solución de problemas
Si Redis no responde:
Verificar si el contenedor/servicio está corriendo en localhost:6379.

Si la base de datos se ralentiza:
Revisar los índices y queries más frecuentes con EXPLAIN.

Si se bloquea el acceso por Rate Limiting:
Ajustar el número de solicitudes permitidas en el middleware.

Si el profiling no muestra datos:
Confirmar que el middleware de monitoreo esté habilitado en main.py.

📌 Reflexión final – Semana 7
En esta semana comprendí la importancia de la optimización y escalabilidad en proyectos reales:

Redis permitió manejar grandes volúmenes de datos con menor latencia.

Optimizar la base de datos demostró cómo pequeños ajustes en índices y consultas mejoran significativamente el rendimiento.

El middleware de Rate Limiting es clave para proteger la API de abusos y garantizar disponibilidad.

Las herramientas de monitoreo y profiling aportan visibilidad del estado de la aplicación, facilitando la toma de decisiones técnicas.

Siento que esta semana marcó un punto de transición: pasamos de construir funcionalidades a pensar en sistemas robustos, seguros y listos para producción.