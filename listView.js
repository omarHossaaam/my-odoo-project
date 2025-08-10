/* @odoo-module */
import { Component } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class ListViewAction extends Component {
setup() {
this.rpc = useService("rpc")
}

async loadRecords(){
const result = this.rpc("/web/dataset/call_kw", {
model: "property",
method: "search_read",
args: [[]],
kwargs: { fields:['id', 'name','postcode', 'data_availability']}

}
)
};

}
ListViewAction.template = "real_state.ListView";
registry.category("actions").add("tag_list_view_action",ListViewAction);
