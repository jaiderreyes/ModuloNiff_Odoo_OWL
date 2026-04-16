/** @odoo-module **/

import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, useState, onWillStart } from "@odoo/owl";

export class NIIFReport extends Component {
    setup() {
        this.orm = useService("orm");
        
        this.state = useState({
            data: []
        });

        onWillStart(async () => {
            await this.loadData();
        });
    }

    async loadData() {
        const result = await this.orm.call("account.move.line", "get_niif_report_data", []);
        this.state.data = result;
    }

    formatCurrency(value) {
        return Number(value || 0).toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    }
}

NIIFReport.template = "custom_niif_accounting.NIIFReport";

registry.category("actions").add("custom_niif_accounting_report", NIIFReport);
