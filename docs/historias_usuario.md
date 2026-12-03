# Historias de Usuario — Gestión de Tareas

> Documento base para crear las historias en **Jira** o **Azure DevOps Boards**.
> Cada historia incluye **Criterios de Aceptación** y **Criterios de Rechazo**,
> además de los casos de prueba asociados (camino feliz, negativo y de límites).

**Proyecto base:** aplicación web "Gestión de Tareas" (login + CRUD de tareas).
**Repositorio:** <https://github.com/lorf543/tarea4-selenium>
**Documentación:** este documento (`docs/historias_usuario.md`) — el tablero
de Jira/Azure DevOps no está disponible (plan gratuito expirado / sin tarjeta
para Azure), por lo que las historias se documentan en el repositorio.

---

## HU-01 · Inicio de sesión

**Como** usuario del sistema
**Quiero** iniciar sesión con mi usuario y contraseña
**Para** acceder de forma segura a mis tareas

### Criterios de aceptación
1. El sistema muestra un formulario con los campos "Usuario" y "Contraseña".
2. Con credenciales válidas (`admin` / `admin123`), al enviar el formulario el usuario es redirigido a la lista de tareas y ve un mensaje de bienvenida.
3. La sesión queda activa y el encabezado muestra el usuario autenticado.

### Criterios de rechazo
1. Con contraseña incorrecta, el sistema muestra el mensaje "Usuario o contraseña incorrectos" y permanece en la página de login.
2. Si algún campo está vacío, el sistema muestra "Debe ingresar usuario y contraseña" y no inicia sesión.
3. No se permite acceder a `/tareas` sin sesión iniciada (redirige al login).

### Casos de prueba automatizados
| ID | Tipo | Descripción |
|----|------|-------------|
| CP01 | Camino feliz | Credenciales válidas acceden a la lista de tareas |
| CP02 | Prueba negativa | Contraseña incorrecta muestra error y no redirige |
| CP03 | Prueba de límites | Campos vacíos (longitud mínima 0) bloquean el acceso |

---

## HU-02 · Crear tarea (Create)

**Como** usuario
**Quiero** crear una tarea con título, descripción y prioridad
**Para** organizar mi trabajo

### Criterios de aceptación
1. El formulario de creación está disponible en la lista de tareas.
2. Al enviar datos válidos (título de 3 a 100 caracteres), la tarea se agrega al listado y se muestra "Tarea creada correctamente".
3. La tarea nueva aparece en la tabla con su título, descripción y prioridad.

### Criterios de rechazo
1. Si el título está vacío, se muestra "El título es obligatorio" y **no** se crea la tarea.
2. Si el título tiene menos de 3 caracteres, se rechaza con mensaje de validación.
3. Si el título excede 100 caracteres, se muestra "El título no puede exceder 100 caracteres" y **no** se crea la tarea.
4. Si la prioridad no es una de las opciones válidas (alta/media/baja), se rechaza.

### Casos de prueba automatizados
| ID | Tipo | Descripción |
|----|------|-------------|
| CP01 | Camino feliz | Crear tarea válida y verificarla en el listado |
| CP02 | Prueba negativa | Título vacío: error y ninguna tarea creada |
| CP03 | Prueba de límites | Título de 100 caracteres (máximo) aceptado; 101 rechazado |

---

## HU-03 · Consultar tareas (Read)

**Como** usuario
**Quiero** buscar mis tareas por título o descripción
**Para** encontrar rápidamente lo que necesito

### Criterios de aceptación
1. El listado muestra todas las tareas del usuario en una tabla.
2. Al buscar un texto que coincide con una tarea, se muestra únicamente esa tarea.
3. La búsqueda es sin distinción de mayúsculas/minúsculas.

### Criterios de rechazo
1. Si no hay coincidencias, se muestra "No se encontraron tareas que coincidan con su búsqueda" y la tabla queda vacía.
2. Si la búsqueda supera 100 caracteres, se muestra "La búsqueda no puede exceder 100 caracteres" y no se ejecuta la consulta.

### Casos de prueba automatizados
| ID | Tipo | Descripción |
|----|------|-------------|
| CP01 | Camino feliz | Buscar una tarea existente y ver solo esa fila |
| CP02 | Prueba negativa | Buscar texto inexistente: mensaje de sin resultados |
| CP03 | Prueba de límites | Búsqueda de 100 caracteres válida; 101 caracteres rechazada |

---

## HU-04 · Actualizar tarea (Update)

**Como** usuario
**Quiero** editar el título, la descripción y la prioridad de una tarea
**Para** mantener mi información al día

### Criterios de aceptación
1. Desde el listado, el botón "Editar" abre el formulario con los valores actuales.
2. Al guardar cambios válidos, se redirige al listado con "Tarea actualizada correctamente" y los nuevos valores son visibles.
3. El botón "Cancelar" regresa al listado sin modificar nada.

### Criterios de rechazo
1. Si el título queda vacío, se muestra "El título es obligatorio" y la tarea **conserva** su valor original.
2. Si el título supera 100 caracteres, se muestra el error de límite y la tarea **no** se modifica.
3. Si la tarea no existe, se muestra "La tarea solicitada no existe".

### Casos de prueba automatizados
| ID | Tipo | Descripción |
|----|------|-------------|
| CP01 | Camino feliz | Editar título y prioridad, verificar en el listado |
| CP02 | Prueba negativa | Título vacío: error y valor original conservado |
| CP03 | Prueba de límites | Título de 101 caracteres rechazado; tarea intacta |

---

## HU-05 · Eliminar tarea (Delete)

**Como** usuario
**Quiero** eliminar una tarea confirmando la acción
**Para** depurar mi lista de pendientes

### Criterios de aceptación
1. El botón "Eliminar" abre una pantalla de confirmación con el título de la tarea.
2. Al confirmar ("Sí, eliminar"), la tarea desaparece del listado y se muestra "Tarea eliminada correctamente".

### Criterios de rechazo
1. Al presionar "Cancelar" en la confirmación, la tarea **no** se elimina y permanece en el listado.
2. Si la tarea ya no existe, se muestra "La tarea solicitada no existe".
3. Eliminar la última tarea deja el listado en su estado vacío con el mensaje "No hay tareas registradas."

### Casos de prueba automatizados
| ID | Tipo | Descripción |
|----|------|-------------|
| CP01 | Camino feliz | Confirmar eliminación: la tarea desaparece |
| CP02 | Prueba negativa | Cancelar la confirmación: la tarea permanece |
| CP03 | Prueba de límites | Eliminar la última tarea: lista en estado 0 (vacía) |

---

## Resumen de cobertura

| Historia | Feliz | Negativo | Límites | Total |
|----------|-------|----------|---------|-------|
| HU-01 Login | ✅ | ✅ | ✅ | 3 |
| HU-02 Crear | ✅ | ✅ | ✅ | 3 |
| HU-03 Consultar | ✅ | ✅ | ✅ | 3 |
| HU-04 Actualizar | ✅ | ✅ | ✅ | 3 |
| HU-05 Eliminar | ✅ | ✅ | ✅ | 3 |
| **Total** | **5** | **5** | **5** | **15** |
