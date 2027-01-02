'use strict';

var core = require('@capacitor/core');

const AgeRange = core.registerPlugin('AgeRange', {
    web: () => Promise.resolve().then(function () { return web; }).then((m) => new m.AgeRangeWeb()),
});

class AgeRangeWeb extends core.WebPlugin {
    async requestAgeRange(_options) {
        throw this.unimplemented('requestAgeRange is not available on the web.');
    }
    async getPluginVersion() {
        return { version: 'web' };
    }
}

var web = /*#__PURE__*/Object.freeze({
    __proto__: null,
    AgeRangeWeb: AgeRangeWeb
});

exports.AgeRange = AgeRange;
//# sourceMappingURL=plugin.cjs.js.map
