import { registerPlugin } from '@capacitor/core';
const AgeRange = registerPlugin('AgeRange', {
    web: () => import('./web').then((m) => new m.AgeRangeWeb()),
});
export * from './definitions';
export { AgeRange };
//# sourceMappingURL=index.js.map