import { describe, expect, test } from "@odoo/hoot";
import { prioritizeExactReferenceOptions } from "@sale_product_exact_reference_search/js/exact_reference_autocomplete";

describe.current.tags("headless");

describe("Sale product exact reference autocomplete", () => {
    test("exact reference is placed before partial references", () => {
        const options = [
            { value: 1, label: "[17857395] ESSENTIAL CAT MIXI 3KG" },
            { value: 2, label: "[10785] SUELO PLASTICO" },
            { value: 3, label: "[785] VITALAIT TOP 60" },
            { label: 'Create "785"' },
        ];

        const result = prioritizeExactReferenceOptions(options, "785");

        expect(result.map((option) => option.value || option.label)).toEqual([
            3,
            1,
            2,
            'Create "785"',
        ]);
    });

    test("unmatched options keep their original order", () => {
        const options = [
            { value: 1, label: "[17857395] ESSENTIAL CAT MIXI 3KG" },
            { value: 2, label: "[10785] SUELO PLASTICO" },
        ];

        expect(prioritizeExactReferenceOptions(options, "785")).toBe(options);
    });
});
