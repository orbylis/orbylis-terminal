
Name:           orbylis-terminal
Version:        27.0
Release:        %autorelease -b 21
Summary:        Terminal emulator with tabs
License:        LGPL-3.0-only AND LGPL-3.0-or-later AND GPL-3.0-or-later
URL:            https://github.com/orbylis/orbylis-terminal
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
# hovered_link
BuildRequires:  libghostty-gtk-devel >= 0.1.0-7
Requires:       libghostty-gtk%{?_isa} >= 0.1.0-7
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(granite-9)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(marble-9)

%description
The terminal of Orbylis Desktop, with tabs, split views and protection against
pasting commands by accident.

It originated at elementary OS (https://github.com/elementary/terminal) and is
now maintained by Orbylis Desktop.

%prep
%autosetup -p1

%build
%meson 
%meson_build

%install
%meson_install
%find_lang org.orbylis.terminal

%check
# as the repositories' CI runs them: a virtual X display, no accessibility bus, software rendering
export LANG=C.UTF-8 NO_AT_BRIDGE=1 GTK_A11Y=none GSK_RENDERER=cairo GSETTINGS_BACKEND=memory GDK_BACKEND=x11
export XDG_RUNTIME_DIR="$(mktemp -d)"
xvfb-run -a -s '-screen 0 1280x800x24' dbus-run-session -- meson test -C %{_vpath_builddir} --print-errorlogs --timeout-multiplier 3

%files -f org.orbylis.terminal.lang
%license COPYING
%{_bindir}/org.orbylis.terminal
%{_datadir}/applications/org.orbylis.terminal.desktop
%{_datadir}/applications/open-pantheon-terminal-here.desktop
%{_datadir}/org.orbylis.terminal/
%{_datadir}/dbus-1/services/org.orbylis.terminal.Launcher.service
%{_datadir}/dbus-1/services/org.orbylis.terminal.service
%{_datadir}/fish/vendor_conf.d/
%{_datadir}/glib-2.0/schemas/org.orbylis.terminal.gschema.xml
%{_datadir}/icons/hicolor/symbolic/status/
%{_mandir}/man1/org.orbylis.terminal.1.gz
%{_metainfodir}/org.orbylis.terminal.metainfo.xml

%changelog
%autochangelog
