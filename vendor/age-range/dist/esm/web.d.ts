import { WebPlugin } from '@capacitor/core';
import type { AgeRangePlugin, AgeRangeResult, RequestAgeRangeOptions } from './definitions';
export declare class AgeRangeWeb extends WebPlugin implements AgeRangePlugin {
    requestAgeRange(_options?: RequestAgeRangeOptions): Promise<AgeRangeResult>;
    getPluginVersion(): Promise<{
        version: string;
    }>;
}
