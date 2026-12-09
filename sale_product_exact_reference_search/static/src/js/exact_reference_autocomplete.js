import { patch } from "@web/core/utils/patch";
import { Many2XAutocomplete } from "@web/views/fields/relational_utils";

const PRODUCT_MODELS = new Set(["product.product", "product.template"]);

export function prioritizeExactReferenceOptions(options, request) {
    const reference = request.trim();
    if (!reference) {
        return options;
    }

    const exactPrefix = `[${reference}]`;
    const isExactReference = (option) =>
        option.value &&
        (option.label === exactPrefix || option.label.startsWith(`${exactPrefix} `));
    const exactOptions = options.filter(isExactReference);
    if (!exactOptions.length) {
        return options;
    }
    return exactOptions.concat(options.filter((option) => !isExactReference(option)));
}

patch(Many2XAutocomplete.prototype, {
    async loadOptionsSource(request) {
        const options = await super.loadOptionsSource(...arguments);
        if (!PRODUCT_MODELS.has(this.props.resModel)) {
            return options;
        }
        return prioritizeExactReferenceOptions(options, request);
    },
});
