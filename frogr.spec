# TODO: update gtk4-update-icon-cache
Summary:	Frogr - Flickr Remote Organizer for GNOME
Summary(pl.UTF-8):	Frogr - zdalny organizator Flickra dla GNOME
Name:		frogr
Version:	1.9
Release:	1
License:	GPL v3
Group:		X11/Applications/Graphics
Source0:	https://download.gnome.org/sources/frogr/1.9/%{name}-%{version}.tar.xz
# Source0-md5:	075a45d89a546d0c84a36f4c2d946023
URL:		https://wiki.gnome.org/Apps/Frogr
BuildRequires:	gettext-tools >= 0.19.7
BuildRequires:	glib2-devel >= 1:2.56
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gtk4-devel >= 4.18
BuildRequires:	json-glib-devel >= 1.2
BuildRequires:	libexif-devel >= 1:0.6.14
BuildRequires:	libgcrypt-devel >= 1.5.0
BuildRequires:	libsoup3-devel >= 3.0
BuildRequires:	libxml2-devel >= 1:2.6.8
BuildRequires:	meson
BuildRequires:	ninja >= 1.5
BuildRequires:	pkgconfig
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRequires:	yelp-tools
Requires(post,postun):	gtk-update-icon-cache
Requires(post,postun):	hicolor-icon-theme
Requires:	glib2%{?_isa} >= 1:2.56
Requires:	gtk4%{?_isa} >= 4.18
Requires:	hicolor-icon-theme
Requires:	json-glib%{?_isa} >= 1.2
Requires:	libexif%{?_isa} >= 1:0.6.14
Requires:	libgcrypt%{?_isa} >= 1.5.0
Requires:	libsoup3%{?_isa} >= 3.0
Requires:	libxml2%{?_isa} >= 1:2.6.8
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Frogr is a small application for the GNOME desktop that allows users
to manage their accounts in the Flickr image hosting website.

%description -l pl.UTF-8
Frogr to mały program dla środowiska GNOME, umożliwiający użytkownikom
zarządzanie swoimi kontami w serwisie zdjęciowym Flickr.

%prep
%setup -q

%build
%meson

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%find_lang %{name} --with-gnome

%clean
rm -rf $RPM_BUILD_ROOT

%post
%update_icon_cache hicolor

%postun
%update_icon_cache hicolor

%files -f %{name}.lang
%defattr(644,root,root,755)
%doc AUTHORS MAINTAINERS NEWS README THANKS TRANSLATORS
%attr(755,root,root) %{_bindir}/frogr
%{_datadir}/frogr
%{_datadir}/metainfo/org.gnome.frogr.metainfo.xml
%{_desktopdir}/org.gnome.frogr.desktop
%{_iconsdir}/hicolor/*x*/apps/org.gnome.frogr.png
%{_iconsdir}/hicolor/scalable/apps/org.gnome.frogr.svg
%{_iconsdir}/hicolor/scalable/apps/org.gnome.frogr-symbolic.svg
%{_mandir}/man1/frogr.1*
