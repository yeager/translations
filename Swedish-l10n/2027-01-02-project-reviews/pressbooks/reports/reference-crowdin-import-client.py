    def import_translations(
        self,
        project_id: int,
        storage_id: int,
        language_ids: Optional[Iterable[str]] = None,
        file_id: Optional[int] = None,
        import_eq_suggestions: Optional[bool] = None,
        auto_approve_imported: Optional[bool] = None,
        translate_hidden: Optional[bool] = None,
        add_to_tm: Optional[bool] = None,
        branch_id: Optional[int] = None,
        import_options: Optional[ImportTranslationsOptions] = None,
    ):
        """
        Import Translations

        `file_id` is used in file-based projects; `branch_id` and `import_options`
        (spreadsheet columns mapping) in string-based projects.

        Link to documentation:
        https://support.crowdin.com/developer/api/v2/#tag/Translations/operation/api.projects.translations.imports
        """

        return self.requester.request(
            method="post",
            path=f"projects/{project_id}/translations/imports",
            request_data={
                "storageId": storage_id,
                "languageIds": language_ids,
                "fileId": file_id,
                "importEqSuggestions": import_eq_suggestions,
                "autoApproveImported": auto_approve_imported,
                "translateHidden": translate_hidden,
                "addToTm": add_to_tm,
                "branchId": branch_id,
                "importOptions": import_options,
            }
        )
