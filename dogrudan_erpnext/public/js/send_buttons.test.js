// Tests of the "GİB'e Doğrudan Gönder" buttons, run with plain node (no packages):
//   node apps/dogrudan_erpnext/dogrudan_erpnext/public/js/send_buttons.test.js
// Each script is run with a fake form; the buttons it adds are compared. Nothing loads this file.

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const SETTINGS = { direct_efatura: 1, direct_earsiv: 1, direct_eirsaliye: 1 };
const FILES = ["sales_invoice.js", "delivery_note.js"];

async function buttons(file, doc, settings = SETTINGS) {
	let handlers;
	const added = [];
	const context = {
		__: (text) => text,
		frappe: {
			ui: { form: { on: (_doctype, events) => (handlers = events) } },
			db: { get_value: () => Promise.resolve({ message: settings }) },
		},
	};
	vm.runInNewContext(fs.readFileSync(path.join(__dirname, file), "utf8"), context, { filename: file });
	const frm = { doc: { docstatus: 1, name: "D-1", is_return: 0, ...doc }, add_custom_button: (label) => added.push(label) };
	handlers.refresh(frm);
	await new Promise((resolve) => setImmediate(resolve));
	return added;
}

const tests = [
	["an open submitted document of a company that sends directly has the button", async () => {
		for (const file of FILES) assert.deepEqual(await buttons(file, {}), ["GİB'e Doğrudan Gönder"], file);
	}],
	["a document closed to e-document sending has none", async () => {
		for (const file of FILES) assert.deepEqual(await buttons(file, { ebelge_closed: 1 }), [], file);
	}],
	["an opening invoice has none, its return has", async () => {
		assert.deepEqual(await buttons("sales_invoice.js", { is_opening: "Yes" }), []);
		assert.deepEqual(await buttons("sales_invoice.js", { is_opening: "Yes", is_return: 1 }), ["GİB'e Doğrudan Gönder"]);
	}],
	["a company that does not send directly, a draft and a return delivery note have none", async () => {
		for (const file of FILES) {
			assert.deepEqual(await buttons(file, {}, {}), [], file);
			assert.deepEqual(await buttons(file, { docstatus: 0 }), [], file);
		}
		assert.deepEqual(await buttons("delivery_note.js", { is_return: 1 }), []);
	}],
];

(async () => {
	for (const [name, body] of tests) {
		await body();
		console.log(`ok - ${name}`);
	}
})().catch((error) => {
	console.error(error);
	process.exit(1);
});
