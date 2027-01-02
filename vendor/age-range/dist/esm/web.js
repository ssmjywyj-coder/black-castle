import { WebPlugin } from '@capacitor/core';
export class AgeRangeWeb extends WebPlugin {
    async requestAgeRange(_options) {
        throw this.unimplemented('requestAgeRange is not available on the web.');
    }
    async getPluginVersion() {
        return { version: 'web' };
    }
}
//# sourceMappingURL=web.js.map