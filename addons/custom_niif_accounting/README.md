# Módulo de Contabilidad NIIF y Reportes (OWL) para Odoo 17

Este submódulo extiende las capacidades estándar de Odoo habilitando la compatibilidad transversal de facturación e inventario con la reglamentación NIIF (Normas Internacionales de Información Financiera), garantizando una "transaccionabilidad" automática desde el PUC local y dotando a Odoo de un nuevo reporte interactivo construido en el framework **OWL**.

## 📖 Para Estudiantes: ¿Cómo instalar esto en tu Odoo personal?

Para utilizar este submódulo en tu instancia o contenedor de tu entorno personal de Odoo, debes seguir estos pasos:

1. **Descargar / Clonar:** Clona o descarga esta carpeta (`custom_niif_accounting`) dentro del directorio `./addons` de tu proyecto personal de Odoo.
2. **Reiniciar Odoo:** Si estás usando Docker, reinicia tu servidor garantizando que Odoo detecte los nuevos archivos (`docker-compose restart`).
3. **Actualizar Lista de Aplicaciones:** En el menú Odoo, activa el modo desarrollador⚙️, ve a `Aplicaciones > Actualizar lista de aplicaciones`.
4. **Instalar el Módulo:** Quita el filtro de "Aplicaciones" de la barra de búsqueda superior, busca "Contabilidad NIIF - OWL Extension", e instálalo.

---

## ⚙️ Manual Guiado: Parametrización y Uso Nativo

El poder de este complemento es que se integra nativamente al ERP, *no inyecta las cuentas por código*. Odoo realiza el trabajo duro y nuestro módulo enriquece dicha data. A continuación, el manual guiado de parametrización desde la interfaz:

### Paso 1: Configurar las bases NIIF en el Catálogo de Cuentas.
1. Ve al menú **Contabilidad > Configuración > Plan de Cuentas**.
2. Abre cualquiera de tus cuentas principales (Por ejemplo, las de tu PUC `1110` Bancos, `4135` Ingresos, `2408` Impuestos, o `5135` Costos).
3. Verás ahora dos campos nuevos: **Código NIIF** y **Descripción NIIF**. Llénalos con la correspondencia internacional para cada una de las cuentas nativas.

### Paso 2: Vincular las cuentas al ciclo operativo
Para lograr facturación e inventario 100% integrados a NIIF, asegúrate de tener parametrizadas las interfaces nativas del ERP de la siguiente manera:

* **Categorías de Productos (El origen de Ventas, Compras e Inventarios)**
  * Menú: `Inventario > Configuración > Categorías de Productos`.
  * Define la "Cuenta de Ingresos" (Ej: 4135), la "Cuenta de Gasto/Costo" (Ej: 5135) y la "Cuenta de valoración de stock" (Ej: 1435). *Odoo arrastrará la etiqueta NIIF de su contraparte nativa al facturar.*
* **Impuestos**
  * Menú: `Contabilidad > Configuración > Impuestos`.
  * Abre, por ejemplo, el *IVA 19%* y dentro de su pestaña *Distribución de facturas*, asigna su "Cuenta de Impuesto" a la 2408.
* **Diarios de Banco y Efectivo**
  * Menú: `Contabilidad > Configuración > Diarios`.
  * Accede al diario Bancario e introduce el PUC 1110 para ingresos y pagos.

### Paso 3: Facturar y Validar Transaccionabilidad
1. Dirígete a **Ventas** o **Clientes > Facturas**.
2. Crea una factura y agrega un producto de tu inventario.
3. Al **CONFIRMAR** la factura, Odoo creará los "Apuntes contables" en segundo plano (visibles en la pestaña _Apuntes Contables_ dentro de esa factura).
4. **Validación:** Ahora verás que automáticamente dentro de los detalles del apunte por renglón se habrán copiado transversalmente las columnas nativas para transaccionabilidad: Código y Descripción NIIF. ¡No es necesario el trabajo manual de conciliación!

---

## 📊 Módulo de Reportes OWL en Tiempo Real
Ya que parametrizaste y facturaste de acuerdo a las guías anteriores, podrás auditar los saldos de tus apuntes bajo modelo NIIF:
1. Ve al módulo **Contabilidad > Reportes > Reporte Financiero NIIF**.
2. Accederás al panel de reportes interactivo *realizado en framework OWL* el cual agrupa créditos, débitos y te brinda balances de situación inmediatos basados en NIIF.
