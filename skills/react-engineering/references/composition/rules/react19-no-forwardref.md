---
title: React 19 API Changes
impact: MEDIUM
impactDescription: cleaner component definitions and context usage
tags: react19, refs, context, hooks
---

## React 19 API Changes

> **⚠️ React 19+ only.** Skip this if you're on React 18 or earlier.

Local correction (2026-11-01): React 19 function components can receive `ref` as a prop. `useContext()` remains supported; `use(context)` is an alternative, not a mandatory replacement. Existing forwardRef components do not require blanket migration. See https://react.dev/reference/react/useContext and https://react.dev/reference/react/forwardRef .

**Legacy-compatible forwardRef pattern (not inherently incorrect):**

```tsx
const ComposerInput = forwardRef<TextInput, Props>((props, ref) => {
  return <TextInput ref={ref} {...props} />
})
```

**Correct (ref as a regular prop):**

```tsx
function ComposerInput({ ref, ...props }: Props & { ref?: React.Ref<TextInput> }) {
  return <TextInput ref={ref} {...props} />
}
```

**Supported useContext pattern:**

```tsx
const value = useContext(MyContext)
```

**Optional use(context) alternative:**

```tsx
const value = use(MyContext)
```

`use()` can also be called conditionally, unlike `useContext()`.
