# Sistema de reservas Little Lemon

Al trabajar con las lecciones de este curso, ha aprendido las habilidades y los conocimientos necesarios para desarrollar el back-end del formulario de reserva del sitio web de Little Lemon. Se le proporcionaron fragmentos de código y su tarea consistió en utilizarlos, además de su propio código, para completar la evaluación final de la pila completa.

Ahora participará en una revisión por pares en la que presentará su evaluación final completada para que dos de sus compañeros la revisen. También deberá revisar los proyectos de dos de sus compañeros.

Los criterios detallados se tratan en la descripción general de los criterios de calificación que figura a continuación.

## Descripción general de los criterios de calificación

Cuando envíe su tarea, otros alumnos del curso revisarán y calificarán su trabajo. Estos son los criterios que utilizarán para evaluar su envío.

 ¿Se ha añadido la aplicación a la lista de aplicaciones instaladas en el archivo de configuración?

¿Se ha actualizado la configuración de la base de datos en el archivo de ajustes?

¿Se han realizado migraciones?

¿Hay tres campos en el formulario de reserva: Nombre, Fecha de reserva y Ranura de reserva?

¿Se abre un selector de fechas al hacer clic en el campo de fecha de reserva del formulario de reserva?

¿Están todas las reservas disponibles como datos JSON en la página de reservas?

¿Está prohibida la duplicación de reservas en una fecha concreta si la hora ya está reservada?

¿El cambio de fecha actualiza los datos de la reserva?

¿Está prohibida la reserva duplicada en una fecha y hora específicas si la franja horaria ya está reservada? 

¿Se pueden visualizar las reservas para una fecha concreta mediante la API?

Si no hay ninguna reserva, ¿se muestra un mensaje de No hay reservas para esa fecha?

¿Se ha utilizado fetch API para recuperar datos de la API?

¿Se selecciona automáticamente la fecha actual al abrir el formulario de reserva?

## Ejemlo de envíos

**Formulario de reserva con una lista de las reservas actuales**   

![](img/1.png)

**No es posible duplicar reservas en el formulario de reserva. Observe cómo las franjas horarias reservadas aparecen en gris.**

![](img/2.png)

**Todas las reservas están disponibles como datos JSON en la página de reservas**

![](img/3.png)

**Todas las reservas para una fecha específica devueltas desde el punto final de la API de reservas, por ejemplo http://127.0.0.1:8000/bookings?date=2022-12-13.**

![](img/4.png)

## Cómo crear su envío

Necesita utilizar **pipenv** para crear el entorno virtual y gestionar las dependencias.

Usted está obligado a utilizar el proyecto Django para su back-end, MySQL como base de datos y JavaScript para manejar los componentes de formulario de la plantilla. HTML con hojas de estilo de apoyo ya están añadidos como parte del código de arranque. También ha recibido el código para un sitio web funcional de Little Lemon como parte del código de inicio del proyecto Django. 

Nombre el directorio del proyecto **littlelemon** y la aplicación **restaurante**. Asegúrese de seguir esta convención de nomenclatura para facilitar el proceso de revisión.

Se le pedirá que envíe su proyecto Django actualizado en una carpeta comprimida. 

**Nota importante**: Puede haber variaciones en cuanto al nombre de usuario y contraseña establecidos para el usuario MySQL dependiendo de la máquina local de su compañero. Tenga en cuenta que la base de datos MySQL a la que accederá es local a su máquina. 

Para saber más sobre cómo comprimir y descomprimir carpetas visite la página 
[Mac](https://support.apple.com/en-ie/guide/mac-help/mchlp2528/mac) o [Windows](https://support.microsoft.com/en-us/windows/zip-and-unzip-files-f6dde0a7-0fec-8294-e1d3-703ed85e7ebc) página de soporte.

## Cómo revisar

Una vez que haya enviado su expediente, deberá revisar el envío de dos pares. Puede ver los pares que debe revisar en la sección "Pares a revisar". Tiene que descargar su carpeta de proyecto comprimida y descomprimirla. A continuación, prepare el entorno virtual e instale todas las dependencias utilizando los siguientes comandos.

```
cd <project directory>

pipenv shell

pipenv install 

python manage.py makemigrations

python manage.py migrate

python manage.py runserver
```

Navegue a la **página Libro** y a la **página Reservas** y realice las acciones de formulario necesarias para calificar la evaluación cuando sea necesario. 