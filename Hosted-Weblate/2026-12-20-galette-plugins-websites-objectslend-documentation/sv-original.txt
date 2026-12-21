---
title: Documentation
description: Object lending and renting
---

This plugin lets members borrow, reserve and give back the objects of the
association, and staff manage them:

* a catalogue of objects, with photos, which can be filtered by category and
  availability,
* a page for each object, with its details, an availability calendar and its
  history,
* borrowing for some days, or reserving for later, with an optional price and
  deposit,
* requests that staff accept or decline, if you wish to approve borrowings,
* emails to borrowers, with return reminders and late notices,
* overdue borrowings, statistics and CSV exports for staff,
* printable object cards, with a QR code to the object page.

> **Note** — This page describes ObjectsLend 3.0, for Galette 1.4.
> 
> Coming from an older version? Read [Upgrading to 3.0](#upgrading-to-30) first.

## Installation

First of all, download the plugin:

* [Get latest ObjectsLend
  plugin!](https://github.com/galette-plugins/plugin-objectslend/releases/latest)
* [Get ObjectsLend plugin nightly
  build!](https://galette.eu/download/plugins/galette-plugin-objectslend-dev.tar.bz2)

Extract the downloaded archive in Galette `plugins` directory. For example,
under linux (replacing `{url}` and `{version}` with correct values):

```bash
$ cd /var/www/html/galette/plugins
$ wget {url}
$ tar xjvf galette-plugin-objectslend-{version}.tar.bz2
```

## Database initialisation

In order to work, this plugin requires several tables in the database. See
[Galette plugins management
interface](https://doc.galette.eu/en/master/plugins/index.html#plugins-managment).

And this is finished; ObjectsLend plugin is installed :)

## Getting started

Once the plugin has been installed, an `Objects lend` group is added to Galette
menu. Its settings are in the `Configuration` menu, under `Plugin settings`.

1. Set the [preferences](#preferences): who can borrow, and how.
2. Create the categories, from `Object categories` in the plugin settings.
3. Add the objects, from `Objects list`.

To discover the plugin, you can also load sample data: as long as there is no
object, a button at the bottom of the preferences adds categories, storage
locations and objects, along with borrowings given to existing members.

> **Warning**
> 
> Do not load sample data on an instance you really use: the borrowings would
> appear in the history of your members.

## Objects

### Categories

Objects are grouped in categories. A category may have a picture, and a number
of **borrow days** used to suggest the return date. Without it, two days are
suggested.

![The form of a category](images/3.0/category_edit.png)

### Adding an object

Only the name is mandatory. Fields left empty are not shown in lists and pages.

![The form of an object](images/3.0/object_edit.png)

* **Price** is the value of the object. Members do not see it.
* **Borrow price** is what a borrower pays, either once or, with **Price per
  rental day**, for each day. The first and last days both count: from the 16th
  to the 18th, three days are paid.
* **Deposit** is shown before borrowing, and staff are reminded to give it back
  on return. It is never recorded as a contribution.
* **Dimensions** are a free text: write the unit along with them.
* **Storage location** tells where the object is. Locations are created from
  `Storage locations`, in the plugin menu; they are only useful if you store
  objects in several places.
* **In maintenance**: the object cannot be borrowed for now (repair, cleaning,
  missing piece...), but it can be reserved for later.
* **Active**: uncheck it once the object is withdrawn (sold, given,
  destroyed...). It can no longer be borrowed, and its history is kept.

Besides its main photo, an object can have up to 8 other photos, shown on its
page.

Amounts use the currency set in Galette preferences.

### Objects list

Members see a catalogue of cards, with a button on each one to borrow, reserve
or give back the object.

![The catalogue, as a member sees it](images/3.0/catalogue.png)

Staff see a table, with more details. Everyone can switch between both with the
buttons above the list.

![The table, as staff see it](images/3.0/list.png)

### Object page

Click on the name of an object to open its page: characteristics, photos, and a
calendar of the days it is taken. Staff also get its history, and its figures
for the last twelve months.

![The page of an object, as staff see it](images/3.0/object.png)

### Object card

A PDF card of the object can be printed, from the table or from the object page.
Its QR code leads to the object page: stick the card on the object, then scan it
to borrow the object or to give it back.

![A printed card, with its QR code](images/3.0/card.png)

## Borrowing

### Borrow or reserve

Choose the first day and the day of return, by typing them or on the calendar.
Days already taken cannot be chosen. The amount to pay is updated as you change
the dates.

![Borrowing an object](images/3.0/borrow.png)

* If the first day is today, the object is borrowed right away.
* If it is later, the object is **reserved**. This is possible even while it is
  borrowed or in maintenance.

A reservation is picked up from its first day, with the **Borrow now** button;
this is also when it is paid. A reservation that nobody picks up stops blocking
the object after its last day.

Staff choose the member they lend the object to, and can change the amount.

### My borrowings

Members find the objects they hold, their reservations and the objects they gave
back on a single page, from their dashboard or the plugin menu. They can give an
object back and cancel a reservation there.

![The borrowings of a member](images/3.0/borrowings.png)

Staff open the same page for any member with **Borrowed objects**, on the member
card.

### Requests

If staff have to accept borrowings, members send a request instead of borrowing.
The days they ask for are kept until staff answer, from `Requests to accept` in
the plugin menu:

![The requests waiting for an answer](images/3.0/requests.png)

* an accepted request becomes a reservation, that the member picks up from its
  first day,
* a declined request frees the days. The reason, if there is one, is sent to the
  member.

### Overdue borrowings

An object is overdue from the day after its expected return. Staff get the
number of overdue objects in the plugin menu, with their list. From the page of
an object, they can send a late return notice to the borrower, when emails are
enabled.

## Emails

Borrowers receive an email:

* when they borrow or reserve an object,
* when staff accept or decline their request,
* the day before the expected return,
* the day after it if the object is not given back, then once a week.

The texts can be changed from `Emails content`, in the `Configuration` menu.
Emails must be enabled in Galette, and members need an email address.

Return reminders and late notices are sent by a command, to run **once a day**
from Galette directory. For example, with a cron job every day at 8:00:

```
0 8 * * * cd /var/www/html/galette && php bin/console objectslend:reminders
```

> **Note**
> 
> As emails contain a link to the object, the address of your instance must be
> set in Galette advanced configuration. Otherwise, the command stops with an
> error.

## Statistics and exports

`Lend statistics` shows the borrowings over time, the most borrowed objects,
those nobody borrowed, late returns, and the objects and their value for each
category.

![The statistics](images/3.0/statistics.png)

* **Borrowings**: the button of the statistics page exports those of the chosen
  period as CSV.
* **Objects**: select them in the table, then choose to export them as CSV or to
  print the list.

## Preferences

Preferences are in the `Configuration` menu, under `Plugin settings`, then
`Objects lend`.

![The plugin preferences](images/3.0/preferences.png)

* **Members can borrow**: when disabled, only staff lend objects and take them
  back.
* **Staff accept requests**: members ask for an object, staff accept or decline.
* **Send emails to borrowers**: see [Emails](#emails).
* **Terms and conditions**: members must accept them each time they borrow an
  object. Leave them empty to ask for nothing.
* **Generate contribution**: when an object with a price is borrowed, the amount
  is recorded as a contribution of the member, with the type and text you
  choose. The type must be a donation one, not a membership fee.
* **Max picture size**: leave 0 to follow Galette preferences.

## Permissions

The plugin adds four permissions to the Galette ones:

| Permission                                                    | Given by default to |
| ------------------------------------------------------------- | ------------------- |
| Create, edit and print objects                                | staff members       |
| Lend objects to members, give them back and see their history | staff members       |
| Manage objects categories and storage locations               | staff members       |
| Remove objects, categories and storage locations              | administrators      |

On this page, "staff" means anyone who has the matching permission. Preferences
are for administrators only.

## For developers

Other plugins can react when an object is requested, reserved, borrowed or given
back. See [the events in the
README](https://github.com/galette-plugins/plugin-objectslend#events).

## Upgrading to 3.0

Objects, borrowings and photos are kept, but some data is converted, and some is
removed.

> **Warning**
> 
> **Back up your database before upgrading**: you cannot go back to the previous
> version without it.

### Before upgrading

* Upgrade Galette to 1.4.
* Check that Galette can write in its photos directory: photos that were only in
  the database are written there during the upgrade. If this fails, they stay in
  the database and you can run the upgrade again.

### Statuses are gone

Statuses mixed up storage places, kinds of borrowing and repairs. They are
converted:

| Before                                         | After                                                                                   |
| ---------------------------------------------- | --------------------------------------------------------------------------------------- |
| Several "in stock" statuses in use             | Storage locations; each object is put where it last was                                 |
| A single "in stock" status in use              | Nothing: there is no location to choose                                                 |
| Object out, with a member                      | Still borrowed by this member                                                           |
| Object out, without a member (repair, lost...) | Object in maintenance                                                                   |
| Borrow duration of a status                    | Borrow days of the category, if its objects were always borrowed with the same duration |
| Statuses that were never used                  | Removed                                                                                 |

### What is removed

* History lines without a member: they recorded stock moves, not borrowings.
* Display preferences: lists and pages show the fields that are filled in.
* The size of thumbnails, which is now fixed.
* The terms and conditions written in the plugin: members have nothing to accept
  until you write your own in the preferences.

### Prices per day

A price per day was charged only once, whatever the duration. It is now charged
**for each day**: check the price of your objects.

### After upgrading

1. Check the objects in maintenance: make them available again, or inactive.
2. Check the storage locations and the borrow days of categories.
3. Write your terms and conditions, if you need some.
4. Check who has the new [permissions](#permissions).
5. Emails to borrowers are enabled: check their texts and add the [daily
   command](#emails), or disable them in the preferences.
