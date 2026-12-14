## Seguridad

**Herramienta de IA:** Claude (Anthropic)

**Prompt:** "¿Cómo puedo mejorar la seguridad de mi API en Django REST con autenticación por token?"

**Recomendaciones:**
1. Limitar los intentos de login (throttling) para frenar ataques de fuerza bruta.
2. Guardar SECRET_KEY y las credenciales de la base de datos en variables de entorno (python-dotenv).
3. Desactivar DEBUG en producción y configurar ALLOWED_HOSTS.
4. Usar HTTPS para que el token y la contraseña no viajen en texto plano.

**Implementada:** N.º 1, throttling del login.
**Archivo:** alumnos_app/views.py
**Motivo:** el login es el único endpoint público. Con un máximo de 5 intentos por minuto se dificulta adivinar contraseñas, sin afectar a los demás endpoints.