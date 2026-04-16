/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { ListRenderer } from "@web/views/list/list_renderer";
import { onMounted } from "@odoo/owl";

// Vamos a parchear el ListRenderer básico (Herencia OWL en Odoo 17)
patch(ListRenderer.prototype, {
    setup() {
        super.setup(...arguments);
        
        onMounted(() => {
            // Este es un ejemplo de cómo agregar lógica custom al montar una vista en OWL.
            // Aquí puedes conectar el backend y leer si estás en el modelo de cuentas (account.account)
            // para alterar estilos, colores, o disparar alertas sobre las cuentas NIIF.
            if (this.props.list.resModel === "account.account") {
                console.log("¡Herencia OWL cargada exitosamente para la vista de cuentas NIIF!");
                // Ejemplo: Podrías buscar filas específicas aquí y modificarlas en el DOM virtual.
            }
        });
    }
});
