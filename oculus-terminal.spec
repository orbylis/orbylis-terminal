
Name:           oculus-terminal
Version:        27.0
Release:        %autorelease -b 21
Summary:        Terminal emulator with tabs
License:        LGPL-3.0-only AND LGPL-3.0-or-later AND GPL-3.0-or-later
URL:            https://github.com/oculus-desktop/oculus-terminal
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz
# New Tab in Toolbox (menu, Ctrl+Alt+Shift+T, launcher action); fold into our repository on the next tag

BuildRequires:  meson
BuildRequires:  xorg-x11-server-Xvfb
BuildRequires:  dbus-daemon
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git
BuildRequires:  pkgconfig(gee-0.8)
BuildRequires:  pkgconfig(ghostty-gtk-1)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(granite-9)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(marble-9)

%description
The terminal of Oculus Desktop, with tabs, split views and protection against
pasting commands by accident.

It originated at elementary OS (https://github.com/elementary/terminal) and is
now maintained by Oculus Desktop.

%prep
%autosetup -p1 -n oculus-terminal-27.0-19

%build
%meson 
%meson_build

%install
%meson_install
%find_lang com.oculusdesktop.terminal

%check
# as the repositories' CI runs them: a virtual X display, no accessibility bus, software rendering
export LANG=C.UTF-8 NO_AT_BRIDGE=1 GTK_A11Y=none GSK_RENDERER=cairo GSETTINGS_BACKEND=memory GDK_BACKEND=x11
export XDG_RUNTIME_DIR="$(mktemp -d)"
xvfb-run -a -s '-screen 0 1280x800x24' dbus-run-session -- meson test -C %{_vpath_builddir} --print-errorlogs --timeout-multiplier 3

%files -f com.oculusdesktop.terminal.lang
%license COPYING
%{_bindir}/com.oculusdesktop.terminal
%{_datadir}/applications/com.oculusdesktop.terminal.desktop
%{_datadir}/applications/open-pantheon-terminal-here.desktop
%{_datadir}/com.oculusdesktop.terminal/
%{_datadir}/dbus-1/services/com.oculusdesktop.terminal.Launcher.service
%{_datadir}/dbus-1/services/com.oculusdesktop.terminal.service
%{_datadir}/fish/vendor_conf.d/
%{_datadir}/glib-2.0/schemas/com.oculusdesktop.terminal.gschema.xml
%{_datadir}/icons/hicolor/symbolic/status/
%{_mandir}/man1/com.oculusdesktop.terminal.1.gz
%{_metainfodir}/com.oculusdesktop.terminal.metainfo.xml

%changelog
%autochangelog
