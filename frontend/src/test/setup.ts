import '@testing-library/jest-dom'

// Test setup for Vitest
// TRACE: STRUCT-001 Testing Strategy

if (!window.matchMedia) {
  window.matchMedia = (query: string) => ({
    matches: false,
    media: query,
    onchange: null,
    addListener: () => undefined,
    removeListener: () => undefined,
    addEventListener: () => undefined,
    removeEventListener: () => undefined,
    dispatchEvent: () => false,
  }) as MediaQueryList
}

window.getComputedStyle = () => ({
  getPropertyValue: () => '0px',
}) as unknown as CSSStyleDeclaration

if (!('ResizeObserver' in globalThis)) {
  globalThis.ResizeObserver = class ResizeObserver {
    observe() {}
    unobserve() {}
    disconnect() {}
  }
}
