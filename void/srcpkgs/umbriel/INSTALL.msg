Umbriel 1.0.0 breaking config changes:
- Custom positional bindings now require --index
- Named [[workspace]] entries use home_output instead of output
- Workspace names must be unique across monitors, remove --name and named workspace-switch --output arguments
- Workspace IDs are now ws-N; read output for the current monitor

Default Mod+1..9 bindings need no changes, run "umbriel config validate" and check custom numeric bindings
Migration: https://docs.noctalia.dev/umbriel/workspaces/
