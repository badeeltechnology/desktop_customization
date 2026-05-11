### Desktop Customization

Frappe app to customize the desktop experience per user or role.

### Features

- Control which desktop icons, workspaces, and sidebars are visible
- Set a fixed sidebar for specific users — only show the sidebars they need
- Skip desktop and redirect users directly to a specific workspace
- Assign profiles by role or individual user
- Global settings to enable/disable customization

### Screenshots

**Desktop Profile**

<img width="1666" height="866" alt="Desktop Profile" src="https://github.com/user-attachments/assets/f15304fa-22ab-4048-9aac-fd4a014b6ba5" />

**Settings Page**

<img width="1674" height="375" alt="Settings Page" src="https://github.com/user-attachments/assets/b9c09a79-3a84-40e4-8566-799a6300f7e8" />

### Setup

1. Install the app
2. Go to **Desktop Customization Settings** and enable it
3. Create a **Desktop Profile** with allowed icons, workspaces, and sidebars
4. Assign users or roles to the profile
5. Ensure this app is **last** in the Installed Applications hooks resolution order

### Installation

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch version-16
bench install-app desktop_customization
```

### License

mit
